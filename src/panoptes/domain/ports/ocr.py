"""OcrPort — image-to-text extraction."""

from typing import Protocol, runtime_checkable


@runtime_checkable
class OcrPort(Protocol):
    """Extracts text from a captured window image (default: Apple Vision).

    This is the named cross-platform seam — a Tesseract adapter would make
    non-macOS support additive (ROADMAP.md).
    """

    def extract_text(self, image: bytes) -> str:
        """Return the text read from an encoded image."""
        ...
