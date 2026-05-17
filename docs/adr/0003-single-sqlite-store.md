# Single SQLite database via sqlite-vec

All Panoptes data — Snapshots, their embeddings, a full-text keyword index, and
Focus Sessions — lives in **one SQLite file**, with vector search provided by
the `sqlite-vec` extension.

We chose this over a dedicated vector database (Chroma, LanceDB) because the
capture and backend components are designed as **separable processes** that both
read and write — combined into one process for the MVP (see ADR 0005), split
later — and SQLite's WAL mode safely supports multi-process, multi-writer
access, keeping that future split free. Keeping everything in one store also
makes RRF fusion and Focus Session analytics plain SQL.

`sqlite-vec` uses brute-force vector search rather than an approximate index,
but at Panoptes's scale (tens of thousands of records, growing slowly) a
brute-force scan runs in milliseconds — and it is *exact*, so it is strictly
more accurate than an ANN index, which only trades recall for speed at millions
of vectors.

## Consequences

If the corpus ever reaches millions of vectors, brute-force latency will
degrade. That is the trigger to add an ANN index or to implement the deferred
retention/compaction policy.
