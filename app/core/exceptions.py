class BrovaError(Exception):
    """Base exception for Brova processing failures."""


class ValidationError(BrovaError):
    """Raised when source image data is invalid."""


class ImageReadError(BrovaError):
    """Raised when encoded image data cannot be decoded."""


class SegmentationError(BrovaError):
    """Raised when foreground extraction cannot produce a usable mask."""
