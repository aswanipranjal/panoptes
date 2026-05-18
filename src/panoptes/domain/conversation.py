"""The Conversation — a persisted multi-turn exchange with Panoptes."""

from datetime import datetime
from enum import Enum
from uuid import UUID, uuid4

from pydantic import BaseModel, Field


class MessageRole(str, Enum):
    """The author of a Message."""

    USER = "user"
    ASSISTANT = "assistant"


class Message(BaseModel):
    """One turn in a Conversation. Embedded and searchable as part of the
    Conversation corpus, which is distinct from the Snapshot corpus. See
    CONTEXT.md.
    """

    id: UUID = Field(default_factory=uuid4)
    conversation_id: UUID
    role: MessageRole
    content: str
    created_at: datetime


class Conversation(BaseModel):
    """A persisted multi-turn exchange between the user and Panoptes, kept as a
    corpus distinct from Snapshots. See CONTEXT.md."""

    id: UUID = Field(default_factory=uuid4)
    started_at: datetime
    title: str | None = None
    messages: list[Message] = Field(default_factory=list)
