"""Conversation endpoints."""

from uuid import UUID

from fastapi import APIRouter

router = APIRouter(prefix="/v1/conversations", tags=["conversations"])


@router.get("/{conversation_id}")
def get_conversation(conversation_id: UUID) -> dict[str, object]:
    """Fetch a Conversation and its messages."""
    raise NotImplementedError
