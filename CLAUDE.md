# Panoptes

A context-aware, privacy-first memory assistant for macOS. Open-source. It
captures on-screen context, stores it locally, and answers natural-language
questions about the user's recent digital history.

## Read these first — they are the design record

- **`CONTEXT.md`** — domain glossary. Use these terms exactly (Snapshot, Focus
  Session, Deny-list, Redaction, Conversation, Memory Note, …).
- **`docs/adr/`** — 5 architecture decisions. Do not contradict an ADR without
  writing a new one.
- **`docs/ROADMAP.md`** — deferred work. Do **not** build these in the MVP.

## Status

Design complete; implementation not started. Throwaway prototype code lives in
`old-artifacts/` — superseded by the design, not reference code.

## Non-negotiable invariants

- **Privacy-first / local-first.** Capture, storage, and inference run
  on-device. The only external egress is the Brave web-search escalation, which
  sends a reformulated query (never raw screen content) and is disclosed to the
  user. See ADR 0002.
- **Single SQLite database** via `sqlite-vec` — vectors + FTS5 keyword index +
  metadata + Conversations + Focus Sessions in one file. See ADR 0003.
- **Ports & adapters** for storage, inference, OCR, embedding, reranking, and
  web search — local default, swappable. See ADR 0002.
- **Single-process MVP**; capture runs as a *separable* background task so it
  can be split into its own daemon later. See ADR 0005.
- **Local-first routing** — answer from the user's history first; escalate to
  web only when needed. See ADR 0001.
- Secrets live in gitignored `.env`; configuration in `config.yml` (read-only
  commented defaults) plus a `settings` JSON row for user overrides.

## Stack

macOS · Python · FastAPI · `sqlite-vec` · Ollama (Qwen2.5-14B +
`nomic-embed-text`) · BGE reranker · Apple Vision OCR · Brave Search ·
menu-bar webview UI.
