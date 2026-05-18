"""Database schema for the single SQLite store (ADR 0003).

Stable tables (Snapshots, Focus Sessions, Conversations, Messages, Memory
Notes, settings) are never dropped. The sqlite-vec vector table is a separate,
rebuildable cache keyed by Snapshot or Message id (ADR 0004), alongside an FTS5
keyword index. DDL is applied by SQLiteStore.initialize().
"""

SCHEMA_VERSION = 1

# DDL statements, populated when the storage adapter is implemented.
DDL: tuple[str, ...] = ()
