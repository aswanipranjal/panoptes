# Local-first with swappable adapters

Panoptes runs capture, storage, and inference **entirely on-device by default** —
nothing leaves the machine except deliberate, visible web-search escalations.
Storage, inference, and every other replaceable backend sit behind port
interfaces so a user can later swap a local backend for a cloud provider of
their choice.

We accept the indirection cost of the adapter pattern because privacy-first is
the product's core promise, and the on-device-vs-cloud choice must remain the
user's rather than being baked into the code.

## Ports

Six port interfaces, each shipping with a local default adapter:

- **StoragePort** — the `sqlite-vec` store (default: a single SQLite file, ADR 0003).
- **InferencePort** — the LLM (default: Qwen2.5-14B via Ollama).
- **EmbeddingPort** — the embedding model (default: `nomic-embed-text` via Ollama).
- **RerankerPort** — the retrieval re-ranker (default: a local BGE cross-encoder).
- **OcrPort** — image-to-text (default: Apple Vision; also the cross-platform seam).
- **WebSearchPort** — the web-search escalation (default: Brave Search).

The macOS screen grab and window-metadata source is deliberately **not** a port —
it is the platform-specific core of the capture module (ADR 0005), and OCR is the
named cross-platform seam.

## Considered Options

- **Cloud-first** — send captures to a hosted model. Rejected: breaks the
  privacy promise outright.
- **Hardcoded local-only** — no abstraction. Rejected: leaves no path to a
  user-chosen cloud backend or to better cloud models later.
