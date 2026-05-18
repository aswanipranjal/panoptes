"""The Memory Note — an explicit, user-stated fact about the user."""

from datetime import datetime
from uuid import UUID, uuid4

from pydantic import BaseModel, Field


class MemoryNote(BaseModel):
    """An explicit, user-stated fact about the user (e.g. 'works at JioStar').

    Kept permanently and injected into the assistant's context on every turn,
    bypassing search. Created and changed only by deliberate user action. See
    CONTEXT.md.
    """

    id: UUID = Field(default_factory=uuid4)
    text: str
    created_at: datetime
    updated_at: datetime
