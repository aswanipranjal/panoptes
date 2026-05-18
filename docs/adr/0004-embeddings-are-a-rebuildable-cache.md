# Embeddings are a rebuildable cache over OCR text

Panoptes stores the raw OCR text of every Snapshot **permanently** and treats
embedding vectors as a **derived, rebuildable cache**. Switching embedding
models later is therefore a supported operation, not a migration dead-end.

The raw text is kept regardless — it is required for the keyword (FTS5) index
and as the context handed to the LLM — so reversibility costs no extra storage.

## Schema shape this implies

- Snapshot text, metadata, and Focus Sessions live in **stable tables that are
  never dropped**.
- Embedding vectors live in a **separate `sqlite-vec` table keyed by Snapshot
  or Conversation Message ID** — it can be dropped and rebuilt independently.
- A settings row records the **embedding model (name + version)** that produced
  the current vectors, so a model/vector mismatch is detectable.

The same rebuildable-cache property applies to **Conversation Messages**, which
are also embedded and searchable as a distinct corpus: their text is the durable
record and their vectors are derived. Re-indexing covers both corpora.

## Re-indexing pipeline

To switch embedding models:

1. Install the new model and update the "current embedding model" setting.
2. Drop the `sqlite-vec` vector table (vector dimension typically changes, so it
   is rebuilt, not edited in place).
3. Re-embed every stored Snapshot and Conversation Message with the new model
   and write the new vectors.
4. Run as a one-time background job — roughly 15–25 minutes per 30 days of
   captured data. Semantic search is degraded until it completes; keyword search
   is unaffected.

Old and new vectors are not comparable, so re-indexing is all-or-nothing.
