# Post-recall branching: a bounded decision DAG

ADR 0001 establishes that Panoptes answers from local history first and lets the
LLM decide what to do after seeing the retrieved context. This ADR specifies the
shape of that post-recall flow.

Every question runs **recall over captured Snapshots first** — unconditionally,
with no prior classification. The LLM then sees the recall results and makes a
single **structured three-way choice**: answer now, request **Focus Session
analytics**, or **escalate to a web search**. The choice is emitted as parsed
structured output (e.g. a JSON object), not a native tool call — ADR 0001's
premise is a modest local model with weak tool-use.

The two escalations are **bounded**:

- Focus Session analytics fires **at most once**.
- Web search fires **at most once**.
- The LLM chooses the order; after an escalation it sees the new context and
  chooses again from the options not yet spent.
- Once both escalations are spent — or the LLM chooses to answer — it **must
  answer**. The flow is therefore a DAG of **at most three LLM decisions**, never
  a loop.

Recall is unconditional rather than one of several routable first queries
because picking the first query blind is the fragile upfront classification
ADR 0001 rejects; recall is cheap (a brute-force vector scan in milliseconds,
ADR 0003) and is the right context for the LLM to reason from regardless.

## Considered Options

- **Single escalation then answer** — the LLM picks exactly one of analytics or
  web, then must answer. Rejected: a question that needs both recall context and
  a duration (e.g. "how long was I stuck on that error?") cannot be answered in
  one turn.
- **Capped agentic loop** — let the LLM call analytics/web freely up to a round
  cap. Rejected: it is still a loop — the closest of the options to the agentic
  multi-tool loop ADR 0001 already rejected — and it leans on reliable tool-use.
- **Always attach analytics** — run recall and a Focus Session summary every
  time, with no analytics branch. Rejected: it spends an aggregation on every
  question and still needs the question's time range extracted upfront.

## Web-egress disclosure

The web search runs automatically within the DAG — there is no pre-call consent
gate, so `/v1/ask` stays a single request with no mid-flow pause. Egress is made
**visible after the fact**: the answer states that the web was searched, and the
UI surfaces the exact reformulated query sent and the sources used. This honours
ADR 0002's "deliberate, visible escalation" and the privacy invariant that the
reformulated query — never raw screen content — is what leaves the machine.

A pre-call consent gate was rejected: with sync ports it forces a two-call
ask/resume protocol, and it interrupts every web-needing answer.

## Consequences

Like ADR 0001, this should be revisited if the local LLM gains strong, reliable
tool-use: a capped agentic loop becomes viable then.
