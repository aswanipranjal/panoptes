"""Memory Note endpoints — explicit, user-managed facts about the user."""

from uuid import UUID

from fastapi import APIRouter

router = APIRouter(prefix="/v1/memory-notes", tags=["memory-notes"])


@router.get("")
def list_memory_notes() -> list[dict[str, object]]:
    """List all Memory Notes."""
    raise NotImplementedError


@router.post("", status_code=201)
def create_memory_note(text: str) -> dict[str, object]:
    """Create a Memory Note."""
    raise NotImplementedError


@router.delete("/{note_id}", status_code=204)
def delete_memory_note(note_id: UUID) -> None:
    """Delete a Memory Note."""
    raise NotImplementedError
