# Single-process MVP with a separable capture module

For the MVP, Panoptes runs as a **single process**: the capture loop runs as a
background task inside the backend process, not as a separate daemon.

We chose this because the MVP is started manually (no launchd auto-start yet),
so the main benefit of a separate capture daemon — fault isolation that keeps
capture alive across a backend crash — is not yet critical, while the cost of
two processes (two entry points, two logs, an IPC mindset) is paid every day.

The capture logic is kept as a **cleanly isolated module** (`start()`/`stop()`,
no coupling to API code) so it can be promoted to its own process later without
a rewrite. The storage layer (`sqlite-vec` on SQLite WAL) already supports
multi-process access, so the future split costs nothing there.

## Consequences

Split the capture loop into its own daemon at the packaging milestone — when
launchd auto-start and fault isolation become worthwhile. Tracked in
`ROADMAP.md` under packaging & distribution.
