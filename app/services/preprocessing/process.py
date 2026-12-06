from __future__ import annotations

from dataclasses import dataclass

import cv2
import numpy as np

from app.core.config import ImageLimits
from app.core.exceptions import SegmentationError
from app.services.ingestion.validate import IngestedImage


@dataclass(frozen=True)
class PreprocessingResult:
    normalized_image: np.ndarray
    segmentation_mask: np.ndarray
    bounding_box: tuple[int, int, int, int]
    quality: dict[str, float | int | bool]


def normalize_image(
    pixels: np.ndarray,
    *,
    max_dimension: int = ImageLimits.normalize_max_dimension,
) -> np.ndarray:
    """Resize pixels only for processing; source bytes remain unchanged."""
    height, width = pixels.shape[:2]
    scale = min(1.0, max_dimension / max(height, width))
    if scale == 1.0:
        return pixels.copy()
    return cv2.resize(
        pixels,
        (round(width * scale), round(height * scale)),
        interpolation=cv2.INTER_AREA,
    )


def segment_foreground(pixels: np.ndarray) -> np.ndarray:
    """Estimate a binary foreground mask using GrabCut with an edge fallback."""
    height, width = pixels.shape[:2]
    if height < 2 or width < 2:
        raise SegmentationError("Image is too small for segmentation")

    mask = np.zeros((height, width), dtype=np.uint8)
    margin_x = max(1, round(width * 0.05))
    margin_y = max(1, round(height * 0.05))
    mask[margin_y : height - margin_y, margin_x : width - margin_x] = cv2.GC_PR_FGD
    border = max(1, round(min(height, width) * 0.01))
    mask[:border, :] = cv2.GC_BGD
    mask[-border:, :] = cv2.GC_BGD
    mask[:, :border] = cv2.GC_BGD
    mask[:, -border:] = cv2.GC_BGD

    bgd_model = np.zeros((1, 65), dtype=np.float64)
    fgd_model = np.zeros((1, 65), dtype=np.float64)
    try:
        cv2.grabCut(
            pixels,
            mask,
            None,
            bgd_model,
            fgd_model,
            5,
            cv2.GC_INIT_WITH_MASK,
        )
        foreground = np.where(
            (mask == cv2.GC_FGD) | (mask == cv2.GC_PR_FGD),
            255,
            0,
        ).astype(np.uint8)
    except cv2.error:
        foreground = np.zeros((height, width), dtype=np.uint8)

    return largest_foreground_component(foreground)


def largest_foreground_component(mask: np.ndarray) -> np.ndarray:
    """Keep the largest connected foreground region and reject empty results."""
    count, labels, stats, _ = cv2.connectedComponentsWithStats(
        mask,
        connectivity=8,
    )
    if count <= 1:
        raise SegmentationError("Segmentation found no foreground")
    largest = 1 + int(np.argmax(stats[1:, cv2.CC_STAT_AREA]))
    result = np.where(labels == largest, 255, 0).astype(np.uint8)
    if cv2.countNonZero(result) == 0:
        raise SegmentationError("Segmentation produced an empty mask")
    return result


def garment_bounding_box(mask: np.ndarray) -> tuple[int, int, int, int]:
    """Return x, y, width, height from a binary foreground mask."""
    coordinates = cv2.findNonZero(mask)
    if coordinates is None:
        raise SegmentationError("Cannot derive a bounding box from an empty mask")
    x, y, width, height = cv2.boundingRect(coordinates)
    return int(x), int(y), int(width), int(height)


def assess_quality(
    pixels: np.ndarray,
    mask: np.ndarray,
    bounding_box: tuple[int, int, int, int],
) -> dict[str, float | int | bool]:
    """Return processing-quality metadata without deciding final job success."""
    gray = cv2.cvtColor(pixels, cv2.COLOR_BGR2GRAY)
    laplacian_variance = float(cv2.Laplacian(gray, cv2.CV_64F).var())
    coverage = float(cv2.countNonZero(mask)) / float(mask.size)
    x, y, width, height = bounding_box
    aspect_ratio = float(width) / float(height) if height else 0.0
    return {
        "laplacian_variance": laplacian_variance,
        "foreground_coverage": coverage,
        "bounding_box_width": width,
        "bounding_box_height": height,
        "aspect_ratio": aspect_ratio,
        "sufficient_resolution": width >= 128 and height >= 128,
        "sufficient_foreground": 0.05 <= coverage <= 0.95,
    }


def preprocess_image(image: IngestedImage) -> PreprocessingResult:
    """Normalize, segment, bound, and assess one ingested garment image."""
    normalized = normalize_image(image.pixels)
    mask = segment_foreground(normalized)
    bounding_box = garment_bounding_box(mask)
    quality = assess_quality(normalized, mask, bounding_box)
    return PreprocessingResult(
        normalized_image=normalized,
        segmentation_mask=mask,
        bounding_box=bounding_box,
        quality=quality,
    )
