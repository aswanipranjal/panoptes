"""The Snapshot — the unit that is captured, embedded, and retrieved."""

from datetime import datetime
from enum import Enum
from uuid import UUID, uuid4

from pydantic import BaseModel, Field, model_validator


class SnapshotKind(str, Enum):
    """Whether a Snapshot's window held the keyboard focus."""

    FOCUSED = "focused"
    AMBIENT = "ambient"


class Snapshot(BaseModel):
    """The captured state of a window at a single moment — its app, window
    title, timestamp, and OCR'd content (after Redaction).

    A Focused Snapshot held the keyboard focus and belongs to a Focus Session.
    An Ambient Snapshot was visible on another display and belongs to no Focus
    Session. See CONTEXT.md.
    """

    id: UUID = Field(default_factory=uuid4)
    kind: SnapshotKind
    captured_at: datetime
    app_name: str
    window_title: str
    content: str = Field(description="OCR text, after Redaction has been applied")
    focus_session_id: UUID | None = Field(
        default=None,
        description="Set if and only if kind is FOCUSED",
    )

    @model_validator(mode="after")
    def _focus_session_matches_kind(self) -> "Snapshot":
        is_focused = self.kind is SnapshotKind.FOCUSED
        if is_focused and self.focus_session_id is None:
            raise ValueError("a Focused Snapshot must have a focus_session_id")
        if not is_focused and self.focus_session_id is not None:
            raise ValueError("an Ambient Snapshot must not have a focus_session_id")
        return self
