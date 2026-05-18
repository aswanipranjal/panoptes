"""The Focus Session — the unit of 'time spent' tracking."""

from datetime import datetime, timedelta
from uuid import UUID, uuid4

from pydantic import BaseModel, Field


class FocusSession(BaseModel):
    """A continuous period during which one OS window held the keyboard focus.

    Bounded by OS window identity: switching to a different window — even of
    the same app — ends the session. A window-title change within the same
    window does not. See CONTEXT.md.
    """

    id: UUID = Field(default_factory=uuid4)
    app_name: str
    window_title: str
    started_at: datetime
    ended_at: datetime | None = Field(
        default=None,
        description="None while the session is still open",
    )

    @property
    def duration(self) -> timedelta | None:
        """Elapsed time, or None while the session is still open."""
        if self.ended_at is None:
            return None
        return self.ended_at - self.started_at
