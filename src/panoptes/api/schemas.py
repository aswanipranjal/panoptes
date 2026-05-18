"""Request and response models for the HTTP API."""

from uuid import UUID

from pydantic import BaseModel, Field

from panoptes.domain.recall import RecallResult


class AskRequest(BaseModel):
    """A user question, optionally continuing an existing Conversation."""

    question: str
    conversation_id: UUID | None = None


class AskResponse(BaseModel):
    """An answer with its provenance."""

    text: str
    sources: list[RecallResult] = Field(default_factory=list)
    web_query: str | None = Field(
        default=None,
        description="Reformulated query sent to web search, if any — shown to "
        "the user to disclose the egress (ADR 0006)",
    )


class ErrorBody(BaseModel):
    """A single error, per the org-wide error response schema."""

    code: str
    message: str
    details: dict[str, object] = Field(default_factory=dict)


class ErrorResponse(BaseModel):
    """The consistent error envelope for all endpoints."""

    error: ErrorBody
