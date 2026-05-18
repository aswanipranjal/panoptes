"""macOS screen-and-window source — the platform-specific core of capture.

Deliberately NOT a port (ADR 0002): OCR is the named cross-platform seam, and
this is the macOS-locked screen-grab + window-metadata code that feeds it.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class WindowFrame:
    """A captured window: its metadata plus the encoded screen image."""

    app_name: str
    window_title: str
    window_id: int
    display_id: int
    image: bytes


class MacOSScreenSource:
    """Reads the focused window and the frontmost window of every other
    display, using ScreenCaptureKit and the Accessibility API."""

    def focused_window(self) -> WindowFrame | None:
        """The window currently holding keyboard focus, or None if it cannot
        be determined."""
        raise NotImplementedError

    def ambient_windows(self) -> list[WindowFrame]:
        """The frontmost window of each display that does not hold focus."""
        raise NotImplementedError
