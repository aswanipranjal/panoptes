"""The capture loop — produces Snapshots from the focused window and the
frontmost window of every other display."""

import threading

from panoptes.domain.ports.embedding import EmbeddingPort
from panoptes.domain.ports.ocr import OcrPort
from panoptes.domain.ports.storage import StoragePort
from panoptes.services.capture.dedup import FrameDeduplicator
from panoptes.services.capture.deny_list import DenyList
from panoptes.services.capture.macos_source import MacOSScreenSource

DEFAULT_POLL_INTERVAL_SECONDS = 60


class CaptureService:
    """The continuous background activity of producing Snapshots (CONTEXT.md).

    A Snapshot is produced on a window-change event or every poll interval,
    whichever comes first. Each tick captures the focused window (a Focused
    Snapshot, attached to a Focus Session) and the frontmost window of every
    other display (an Ambient Snapshot). Near-duplicate frames are skipped
    before OCR. Focus Sessions are bounded by OS window identity.

    Runs in its own thread so it stays a cleanly separable module (ADR 0005).
    """

    def __init__(
        self,
        *,
        storage: StoragePort,
        ocr: OcrPort,
        embedding: EmbeddingPort,
        deny_list: DenyList,
        source: MacOSScreenSource,
        deduplicator: FrameDeduplicator,
        poll_interval_seconds: int = DEFAULT_POLL_INTERVAL_SECONDS,
    ) -> None:
        self._storage = storage
        self._ocr = ocr
        self._embedding = embedding
        self._deny_list = deny_list
        self._source = source
        self._deduplicator = deduplicator
        self._poll_interval_seconds = poll_interval_seconds
        self._thread: threading.Thread | None = None
        self._stop_event = threading.Event()

    def start(self) -> None:
        """Start the capture loop in a background thread."""
        if self._thread is not None:
            return
        self._stop_event.clear()
        self._thread = threading.Thread(
            target=self._run, name="panoptes-capture", daemon=True
        )
        self._thread.start()

    def stop(self) -> None:
        """Signal the capture loop to stop and wait for the thread to exit."""
        self._stop_event.set()
        if self._thread is not None:
            self._thread.join()
            self._thread = None

    def _run(self) -> None:
        """The capture loop. Exits when stop() is signalled."""
        raise NotImplementedError

    def _capture_tick(self) -> None:
        """Capture the focused and ambient windows once: Deny-list check,
        screen grab, near-duplicate skip, OCR, Redaction, embed, store."""
        raise NotImplementedError
