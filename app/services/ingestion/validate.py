from __future__ import annotations

from dataclasses import dataclass
from hashlib import sha256

import cv2
import numpy as np

from app.core.config import ImageLimits
from app.core.exceptions import ImageReadError, ValidationError


@dataclass(frozen=True)
class IngestedImage:
    image_id: str
    pixels: np.ndarray
    width: int
    height: int
    byte_size: int


def ingest_bytes(
    image_bytes: bytes,
    *,
    limits: ImageLimits | None = None,
    duplicate_ids: set[str] | None = None,
) -> IngestedImage:
    """Validate encoded image bytes and decode them unchanged."""
    limits = limits or ImageLimits()
    if not image_bytes:
        raise ValidationError("Image bytes are empty")
    if len(image_bytes) > limits.max_bytes:
        raise ValidationError(
            f"Image exceeds the {limits.max_bytes}-byte size limit"
        )

    image_id = sha256(image_bytes).hexdigest()
    if duplicate_ids and image_id in duplicate_ids:
        raise ValidationError("Duplicate image content")

    encoded = np.frombuffer(image_bytes, dtype=np.uint8)
    pixels = cv2.imdecode(encoded, cv2.IMREAD_UNCHANGED)
    if pixels is None:
        raise ImageReadError("Image data could not be decoded")

    if pixels.ndim == 2:
        pixels = cv2.cvtColor(pixels, cv2.COLOR_GRAY2BGR)
    elif pixels.shape[2] == 4:
        pixels = cv2.cvtColor(pixels, cv2.COLOR_BGRA2BGR)
    elif pixels.shape[2] != 3:
        raise ValidationError("Unsupported image channel count")

    height, width = pixels.shape[:2]
    if width > limits.max_dimension or height > limits.max_dimension:
        raise ValidationError(
            f"Image dimensions exceed the {limits.max_dimension}-pixel limit"
        )
    if width < limits.min_dimension or height < limits.min_dimension:
        raise ValidationError(
            f"Image dimensions are below the {limits.min_dimension}-pixel minimum"
        )

    return IngestedImage(
        image_id=image_id,
        pixels=pixels,
        width=width,
        height=height,
        byte_size=len(image_bytes),
    )
