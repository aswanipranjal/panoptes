"""AppleVisionOcr — the OcrPort implementation using the macOS Vision
framework."""


class AppleVisionOcr:
    """Implements OcrPort using Apple's Vision framework for on-device text
    recognition.

    The named cross-platform seam — a Tesseract adapter would make non-macOS
    support additive (ROADMAP.md).
    """

    def extract_text(self, image: bytes) -> str:
        raise NotImplementedError
