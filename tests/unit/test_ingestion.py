import cv2
import numpy as np
import pytest

from app.core.exceptions import ImageReadError, ValidationError
from app.services.ingestion.validate import ingest_bytes


def encode_png(pixels: np.ndarray) -> bytes:
    ok, encoded = cv2.imencode(".png", pixels)
    assert ok
    return encoded.tobytes()


def test_ingestion_decodes_png_without_changing_image_bytes():
    pixels = np.full((128, 128, 3), 200, dtype=np.uint8)
    source = encode_png(pixels)

    ingested = ingest_bytes(source)

    assert ingested.image_id
    assert ingested.width == 128
    assert ingested.height == 128
    assert ingested.byte_size == len(source)


def test_duplicate_detection_is_content_based():
    source = encode_png(np.full((128, 128, 3), 100, dtype=np.uint8))
    first = ingest_bytes(source)

    with pytest.raises(ValidationError, match="Duplicate"):
        ingest_bytes(source, duplicate_ids={first.image_id})


def test_ingestion_rejects_too_small_image():
    source = encode_png(np.zeros((32, 32, 3), dtype=np.uint8))

    with pytest.raises(ValidationError, match="below"):
        ingest_bytes(source)


def test_ingestion_rejects_corrupt_image():
    with pytest.raises(ImageReadError):
        ingest_bytes(b"not an image")
