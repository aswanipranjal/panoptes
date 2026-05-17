# Panoptes: Context-Aware AI Assistant

**A context-aware, privacy-first memory assistant for your Mac.**

Panoptes continuously captures what's on your screen, stores it entirely on your
device, and lets you ask natural-language questions about your recent digital
history — *"what was that error I saw this morning?"*, *"how long was I in Slack
today?"*, *"what was that article I read yesterday?"*

## 🔒 Privacy first

Panoptes is built so your screen data never leaves your machine:

- **Capture, storage, and inference are all local.** OCR, the vector store, and
  the language model all run on-device.
- **Sensitive surfaces are never captured.** A Deny-list excludes password
  managers, banking, and any app you add; capture can be paused at any time from
  the menu bar.
- **The one deliberate exception is web search.** When a question genuinely
  needs current information, Panoptes escalates to a web search — sending a
  reformulated query (never your raw screen content), and telling you it did so.

## 🚀 How it works

- **Capture** — watches your focused window, reads it with Apple's Vision OCR,
  and stores the text. Event-driven, de-duplicated, and aware of how long you
  spend in each window.
- **Storage** — a single local SQLite database (`sqlite-vec`) holding captured
  text, semantic embeddings, a keyword index, and your conversations.
- **Assistant** — answers a question by retrieving the most relevant captures
  (hybrid semantic + keyword search, re-ranked locally) and passing them to a
  local LLM. It answers from your history first, and escalates to the web only
  when needed.

The UI is a small panel that lives in your menu bar.

## 🛠 Tech stack

* **UI:** web-tech panel hosted in a macOS menu-bar webview
* **Backend API:** FastAPI (Python)
* **Storage:** SQLite with `sqlite-vec` — one local database (vectors, keyword
  index, metadata, conversations)
* **Inference:** Qwen2.5-14B via [Ollama](https://ollama.com) (local);
  `nomic-embed-text` embeddings; local BGE re-ranker
* **OCR:** Apple Vision framework
* **Web search:** Brave Search API (escalation only)

## 🚧 Status

**In development.** The design is complete; implementation is early. Panoptes
targets **macOS** for now.

## 📖 Documentation

* [Domain glossary](CONTEXT.md)
* [Architecture decisions](docs/adr/)
* [Development roadmap](docs/ROADMAP.md)

## A note on Redaction

As a safety net, Panoptes redacts *structured* secrets (API keys, tokens,
credit-card numbers) from captured text before storing it. **It cannot reliably
detect passwords** — a password has no recognizable shape in text. The real
protection for sensitive apps is the **Deny-list** — not capturing them at all.
Treat Redaction as a backstop, not a guarantee.

## Setup

Panoptes is not yet packaged for general use. Prerequisites for running from
source:

- macOS, with **Screen Recording** permission granted to Panoptes.
- [Ollama](https://ollama.com) with the `qwen2.5:14b` and `nomic-embed-text`
  models pulled.
- A [Brave Search API](https://brave.com/search/api/) key for web search.

Copy `.env.example` to `.env` and fill in your keys. Application configuration
lives in `config.yml`.

## License

Panoptes is intended to be released as open source; the license is to be
finalized.
