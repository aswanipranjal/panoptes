"""SQLiteStore — the StoragePort implementation over one SQLite file."""

from collections.abc import Sequence
from datetime import datetime
from pathlib import Path
from uuid import UUID

from panoptes.domain.conversation import Conversation, Message
from panoptes.domain.focus_session import FocusSession
from panoptes.domain.memory_note import MemoryNote
from panoptes.domain.recall import Corpus, RecallResult
from panoptes.domain.snapshot import Snapshot


class SQLiteStore:
    """The single store (ADR 0003): Snapshots, sqlite-vec vectors, the FTS5
    index, Focus Sessions, Conversations, Memory Notes, and settings — all in
    one SQLite file opened in WAL mode.

    Implements StoragePort. The interface is large by design (one swap unit);
    this module is expected to be split into per-table helper modules once it
    approaches the file-length limit.
    """

    def __init__(self, database_path: Path) -> None:
        self._database_path = database_path

    def initialize(self) -> None:
        raise NotImplementedError

    def close(self) -> None:
        raise NotImplementedError

    def add_snapshot(self, snapshot: Snapshot) -> None:
        raise NotImplementedError

    def get_snapshots(self, ids: Sequence[UUID]) -> list[Snapshot]:
        raise NotImplementedError

    def upsert_embedding(
        self, corpus: Corpus, ref_id: UUID, vector: Sequence[float]
    ) -> None:
        raise NotImplementedError

    def drop_embeddings(self) -> None:
        raise NotImplementedError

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
        raise NotImplementedError

    def open_focus_session(self, session: FocusSession) -> None:
        raise NotImplementedError

    def close_focus_session(self, session_id: UUID, ended_at: datetime) -> None:
        raise NotImplementedError

    def focus_sessions(
        self,
        *,
        after: datetime,
        before: datetime,
        app_name: str | None = None,
    ) -> list[FocusSession]:
        raise NotImplementedError

    def create_conversation(self, conversation: Conversation) -> None:
        raise NotImplementedError

    def add_message(self, message: Message) -> None:
        raise NotImplementedError

    def get_conversation(self, conversation_id: UUID) -> Conversation | None:
        raise NotImplementedError

    def list_memory_notes(self) -> list[MemoryNote]:
        raise NotImplementedError

    def add_memory_note(self, note: MemoryNote) -> None:
        raise NotImplementedError

    def update_memory_note(self, note: MemoryNote) -> None:
        raise NotImplementedError

    def delete_memory_note(self, note_id: UUID) -> None:
        raise NotImplementedError

    def get_setting(self, key: str) -> str | None:
        raise NotImplementedError

    def set_setting(self, key: str, value: str) -> None:
        raise NotImplementedError
