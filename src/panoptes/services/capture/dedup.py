"""Frame de-duplication — skip a capture tick whose image is a near-duplicate
of the previous one, before paying for OCR."""


class FrameDeduplicator:
    """Detects near-duplicate frames per capture stream using a perceptual
    hash (dHash) with a conservative threshold.

    A capture stream is keyed per Focus Session for Focused Snapshots and per
    display for Ambient Snapshots. The threshold is deliberately tight: a false
    duplicate loses data, while a false non-duplicate only costs a little
    storage and OCR.
    """

    def __init__(self, max_hamming_distance: int = 2) -> None:
        self._max_hamming_distance = max_hamming_distance
        self._last_hash: dict[str, object] = {}

    def is_near_duplicate(self, stream_key: str, image: bytes) -> bool:
        """Whether `image` is a near-duplicate of the last frame seen on
        `stream_key`. Records the new hash as a side effect."""
        raise NotImplementedError
