"""Recall types — the result of querying the user's history, and the result
of a web-search escalation."""

from datetime import datetime
from enum import Enum
from uuid import UUID

from pydantic import BaseModel, Field


class Corpus(str, Enum):
    """Which body of history a recall result was drawn from."""

    SNAPSHOT = "snapshot"
    CONVERSATION = "conversation"


class RecallResult(BaseModel):
    """One hit from a recall query, tagged with the Corpus it came from — the
    Snapshot corpus (what the user saw) or the Conversation corpus (what the
    user discussed). Every recall result carries this tag. See CONTEXT.md.
    """

    corpus: Corpus
    ref_id: UUID = Field(description="Snapshot id, or Message id, per corpus")
    score: float
    content: str
    occurred_at: datetime
    app_name: str | None = Field(
        default=None, description="Set when corpus is SNAPSHOT"
    )
    window_title: str | None = Field(
        default=None, description="Set when corpus is SNAPSHOT"
    )


class WebResult(BaseModel):
    """One result from a web-search escalation (ADR 0001, ADR 0006)."""

    title: str
    url: str
    snippet: str
