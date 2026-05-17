# Local-first with swappable adapters

Panoptes runs capture, storage, and inference **entirely on-device by default** —
nothing leaves the machine except deliberate, visible web-search escalations.
Storage and inference sit behind port interfaces so a user can later swap a
local backend for a cloud provider of their choice.

We accept the indirection cost of the adapter pattern because privacy-first is
the product's core promise, and the on-device-vs-cloud choice must remain the
user's rather than being baked into the code.

## Considered Options

- **Cloud-first** — send captures to a hosted model. Rejected: breaks the
  privacy promise outright.
- **Hardcoded local-only** — no abstraction. Rejected: leaves no path to a
  user-chosen cloud backend or to better cloud models later.
