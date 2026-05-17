# Panoptes

A context-aware, privacy-first AI assistant that runs entirely on the user's
computer. It continuously captures what is on screen, stores it locally, and
lets the user query their recent digital history in natural language.

## Language

**Snapshot**:
The captured state of a window at a single moment in time — its app, window
title, timestamp, and OCR'd content. The unit that is embedded and retrieved.
A Snapshot is either Focused or Ambient.
_Avoid_: screenshot, screen_snapshot, capture, screen_1/screen_2.

**Focused Snapshot**:
A Snapshot of the window that held the keyboard focus. Belongs to a Focus
Session.

**Ambient Snapshot**:
A Snapshot of a window that was visible but not focused — e.g. the frontmost
window on a secondary monitor. Has no Focus Session.

**Focus Session**:
A continuous period during which one window held the keyboard focus, with a
start, an end, and therefore a duration. The unit of "time spent" tracking.
_Avoid_: session, dwell, visit.

**Capture**:
The continuous background activity of producing Snapshots from the focused
window.

**Deny-list**:
The set of apps and windows Panoptes refuses to capture (password managers,
banking, and anything the user adds).

**Redaction**:
Replacing structured secret-shaped text (API keys and tokens, card numbers)
in a Snapshot's content with typed placeholders before it is stored — a safety
net behind the Deny-list. It does not detect passwords (no detectable shape)
or PII such as emails and phone numbers.

**Conversation**:
A persisted multi-turn exchange between the user and Panoptes. Its messages are
embedded and searchable, kept as a corpus distinct from Snapshots.
_Avoid_: chat, thread, session (— a Session is a Focus Session).

**Memory Note**:
An explicit, user-stated fact about the user (e.g. "works at JioStar"), kept
permanently and injected into the assistant's context on every turn — bypassing
search. Created and changed only by deliberate user action.
_Avoid_: fact, profile, preference.

## Relationships

- A **Snapshot** is discarded entirely if its window matches the **Deny-list**
- **Redaction** is applied to a Snapshot's content before storage
- A **Snapshot** is embedded and retrieved as a single unit
- A **Focus Session** contains one or more **Focused Snapshots** taken while its
  window was focused
- An **Ambient Snapshot** belongs to no **Focus Session**
- Topic-level "time spent" is an analytics layer over **Snapshots** and is not
  yet built
- A recall query searches two distinct corpora — **Snapshots** (what the user
  saw) and **Conversations** (what the user discussed) — and every result is
  tagged with which one it came from
- **Memory Notes** are injected into every turn directly and are never part of
  a recall query

## Example dialogue

> **Dev:** "When the user asks 'what was that error,' what do we search over?"
> **Domain expert:** "**Snapshots**. We find the focused-window **Snapshot**
> whose content best matches, and show which app and time it came from."

## Flagged ambiguities

- "Snapshot" previously meant one OCR blob per monitor; resolved — a Snapshot is
  now per focused window.
- Decomposing a Snapshot into semantic regions ("Component") was considered and
  deferred — a Snapshot is currently captured and embedded whole.
- The project is called "Panoptes" in the README but "mini-bird" in the code
  and `pyproject.toml` — resolved: the name is **Panoptes**.
