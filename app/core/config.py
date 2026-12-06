from dataclasses import dataclass


@dataclass(frozen=True)
class ImageLimits:
    max_bytes: int = 20 * 1024 * 1024
    max_dimension: int = 4096
    min_dimension: int = 64
    normalize_max_dimension: int = 2048
