"""The Capture module — the continuous background activity of producing
Snapshots.

Kept cleanly isolated (start()/stop(), no API coupling) so it can be promoted
to its own process later (ADR 0005).
"""

from panoptes.services.capture.service import CaptureService

__all__ = ["CaptureService"]
