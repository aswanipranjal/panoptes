"""FastAPI application factory."""

from fastapi import FastAPI

from panoptes.api.routes import ask, capture, conversations, health, memory_notes
from panoptes.services.assistant import AssistantService
from panoptes.services.capture import CaptureService


def create_app(
    *, assistant: AssistantService, capture_service: CaptureService
) -> FastAPI:
    """Build the FastAPI app and register routes.

    Sync route handlers run in FastAPI's threadpool (the ports are sync). The
    services the handlers depend on are stored on `app.state` by this factory,
    which is the composition root's single wiring point.
    """
    app = FastAPI(title="Panoptes", version="0.1.0")
    app.state.assistant = assistant
    app.state.capture = capture_service
    app.include_router(health.router)
    app.include_router(ask.router)
    app.include_router(conversations.router)
    app.include_router(memory_notes.router)
    app.include_router(capture.router)
    return app
