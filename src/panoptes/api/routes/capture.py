"""Capture-control endpoints — pause/resume the capture loop."""

from fastapi import APIRouter

router = APIRouter(prefix="/v1/capture", tags=["capture"])


@router.post("/pause")
def pause_capture() -> dict[str, str]:
    """Pause the capture loop."""
    raise NotImplementedError


@router.post("/resume")
def resume_capture() -> dict[str, str]:
    """Resume the capture loop."""
    raise NotImplementedError
