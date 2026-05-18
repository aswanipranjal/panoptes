# Panoptes Roadmap — Deferred Work

Items deliberately cut from the MVP during design. Each was a real decision —
see the referenced grilling question.

## Deferred

- **Snapshot decomposition into Components** — split a window capture into
  semantic regions (header / main content / sidebar) and embed each separately
  for more precise retrieval. MVP embeds the whole window as one unit. (Q3/Q4)

- **Topic-level time tracking** — "time spent per topic" via semantic clustering
  of Snapshots, beyond the per-window Focus Session. An analytics layer over
  already-stored data; no capture rework needed. (Q7)

- **Retention & compaction** — auto-delete or summarize Snapshots older than N
  days. MVP keeps everything forever; storage grows unbounded until this lands.
  Also the trigger point if vector search ever slows at millions of rows. (Q9)

- **Full retrieval pipeline** — exponential temporal decay with historical-query
  detection, and MMR diversity de-duplication. MVP does light recency weighting
  and light dedup only. (Q12)

- **Native app** — a native macOS client reusing the backend HTTP API. MVP
  ships a local web app; the API is built to be client-agnostic. (Q17)

- **Cross-platform support** — a Tesseract OCR adapter and non-macOS builds. MVP
  is macOS-only (Apple Vision OCR, Metal inference). OCR sits behind a port to
  make this additive. (Q19)

- **Auto-inferred Memory Notes ("the magic")** — Panoptes extracting durable
  facts about the user from Snapshots and Conversations, and detecting when a
  fact has gone stale, instead of explicit-only. MVP supports only
  user-stated/user-managed notes. (Q23/Q24)

- **Embedding-model switching & re-indexing** — the MVP assumes a single, fixed
  embedding model for the database's lifetime. ADR 0004 still designs the vectors
  as a rebuildable cache and the settings row still records the model id, but the
  re-index pipeline and the startup model/vector mismatch handling are not built.
  Until then, changing the embedding model is unsupported.

- **Browser URL capture** — capture the active tab's URL (per-browser
  AppleScript, or a browser extension) to enable true URL-based Deny-list rules
  and to enrich browser Snapshots with URL metadata for retrieval and
  analytics. MVP relies on window-title pattern rules only. (Q27)

- **Packaging & distribution** — Panoptes is intended as an open-source
  project. The MVP is started manually; a proper distribution story is needed:
  splitting the capture loop into its own daemon process (it runs as a
  background task inside the backend for the MVP — see ADR 0005), process
  lifecycle (launchd LaunchAgent for auto-start/restart), a CLI installer or
  signed macOS `.app` bundle, the first-run permissions flow (Screen Recording,
  Accessibility), and contributor setup docs. (Q26/Q29)
