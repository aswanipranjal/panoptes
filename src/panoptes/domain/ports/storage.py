"""StoragePort — the single contract over the sqlite-vec store."""

from collections.abc import Sequence
from datetime import datetime
from typing import Protocol, runtime_checkable
from uuid import UUID

from panoptes.domain.conversation import Conversation, Message
from panoptes.domain.focus_session import FocusSession
from panoptes.domain.memory_note import MemoryNote
from panoptes.domain.recall import Corpus, RecallResult
from panoptes.domain.snapshot import Snapshot


@runtime_checkable
class StoragePort(Protocol):
    """The single contract over the one SQLite database (ADR 0003): Snapshots,
    their embedding vectors, the FTS5 keyword index, Focus Sessions,
    Conversations, Memory Notes, and the settings row.

    One adapter — the sqlite-vec store — implements all of it. Hybrid recall
    (vector + FTS5 + RRF fusion) is plain cross-table SQL inside that adapter.
    """

    def initialize(self) -> None:
        """Create the schema if absent and open the connection in WAL mode."""
        ...

    def close(self) -> None:
        """Release the database connection."""
        ...

    # --- Snapshots --------------------------------------------------------
    def add_snapshot(self, snapshot: Snapshot) -> None:
        """Persist a Snapshot's text and metadata, and index it for FTS5."""
        ...

    def get_snapshots(self, ids: Sequence[UUID]) -> list[Snapshot]:
        """Fetch Snapshots by id, for hydrating recall results."""
        ...

    # --- Embedding vectors — a rebuildable cache (ADR 0004) ---------------
    def upsert_embedding(
        self, corpus: Corpus, ref_id: UUID, vector: Sequence[float]
    ) -> None:
        """Store the embedding vector for a Snapshot or a Conversation Message."""
        ...

    def drop_embeddings(self) -> None:
        """Drop the entire vector table. Used by the (deferred) re-index
        pipeline; see ADR 0004 and ROADMAP.md."""
        ...

    # --- Hybrid recall — vector + FTS5 + RRF fusion (ADR 0003) ------------
    def recall(
        self,
        *,
        query_text: str,
        query_vector: Sequence[float],
        after: datetime | None = None,
        before: datetime | None = None,
        app_name: str | None = None,
        limit: int = 50,
    ) -> list[RecallResult]:
        """Hybrid recall across the Snapshot and Conversation corpora. Each
        result is tagged with the Corpus it came from."""
        ...

    # --- Focus Sessions ---------------------------------------------------
    def open_focus_session(self, session: FocusSession) -> None:
        """Record the start of a Focus Session."""
        ...

    def close_focus_session(self, session_id: UUID, ended_at: datetime) -> None:
        """Mark a Focus Session ended."""
        ...

    def focus_sessions(
        self,
        *,
        after: datetime,
        before: datetime,
        app_name: str | None = None,
    ) -> list[FocusSession]:
        """Focus Sessions overlapping a time range — the 'time spent' query."""
        ...

    # --- Conversations ----------------------------------------------------
    def create_conversation(self, conversation: Conversation) -> None:
        """Persist a new Conversation."""
        ...

    def add_message(self, message: Message) -> None:
        """Append a Message to a Conversation and index it for FTS5."""
        ...

    def get_conversation(self, conversation_id: UUID) -> Conversation | None:
        """Fetch a Conversation with its Messages."""
        ...

    # --- Memory Notes -----------------------------------------------------
    def list_memory_notes(self) -> list[MemoryNote]:
        """All Memory Notes — injected into every assistant turn."""
        ...

    def add_memory_note(self, note: MemoryNote) -> None:
        """Persist a new Memory Note."""
        ...

    def update_memory_note(self, note: MemoryNote) -> None:
        """Update an existing Memory Note."""
        ...

    def delete_memory_note(self, note_id: UUID) -> None:
        """Delete a Memory Note."""
        ...

    # --- Settings ---------------------------------------------------------
    def get_setting(self, key: str) -> str | None:
        """Read a user-override setting value."""
        ...

    def set_setting(self, key: str, value: str) -> None:
        """Write a user-override setting value."""
        ...
