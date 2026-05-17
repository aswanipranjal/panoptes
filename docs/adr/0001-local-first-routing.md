# Local-first routing with web escalation

Panoptes routes each question by always running the **local query first**
(recall over captured Snapshots, or analytics over Focus Sessions), then letting
the LLM decide — with the retrieved context already in front of it — whether to
answer directly or escalate to a web search.

We chose this over classifying intent upfront because routing quality depends on
the **local LLM**, and judging "is this retrieved context sufficient?" *after*
seeing the data is far more reliable for a modest local model than classifying a
question's intent blind. It also keeps the private, on-device path as the
default and makes web egress a deliberate, visible escalation — which fits
Panoptes's privacy-first goal.

## Considered Options

- **Upfront LLM classifier** — classify recall/analytics/web before querying.
  Rejected: blind classification is the fragile step on weak local models.
- **Full agentic multi-tool loop** — let the LLM call all tools freely until
  satisfied. Rejected: too dependent on strong tool-use; slower.
- **Deterministic rule router** — keyword/regex rules pick the destination.
  Rejected: brittle across phrasings the rules don't anticipate.

## Consequences

This decision should be revisited if the local LLM is later swapped for a model
with strong, reliable tool-use — upfront classification or a full agentic loop
become viable then.
