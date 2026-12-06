import cv2
import numpy as np

from app.services.preprocessing.process import (
    garment_bounding_box,
    normalize_image,
    segment_foreground,
)


def test_normalization_preserves_aspect_ratio():
    pixels = np.zeros((400, 800, 3), dtype=np.uint8)

    normalized = normalize_image(pixels, max_dimension=200)

    assert normalized.shape[:2] == (100, 200)


def test_segmentation_returns_bounded_foreground():
    pixels = np.full((256, 256, 3), 230, dtype=np.uint8)
    cv2.rectangle(pixels, (64, 48), (192, 208), (30, 90, 180), -1)

    mask = segment_foreground(pixels)
    x, y, width, height = garment_bounding_box(mask)

    assert cv2.countNonZero(mask) > 0
    assert 0 <= x < 256
    assert 0 <= y < 256
    assert width > 0
    assert height > 0
