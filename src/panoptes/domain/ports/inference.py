"""InferencePort — the local large language model."""

from collections.abc import Iterator, Sequence
from typing import Protocol, TypeVar, runtime_checkable

from pydantic import BaseModel

from panoptes.domain.conversation import Message

DecisionT = TypeVar("DecisionT", bound=BaseModel)


@runtime_checkable
class InferencePort(Protocol):
    """The language model (default: Qwen2.5-14B via Ollama).

    Generation only — the answer-vs-escalate routing logic lives in the routing
    service (ADR 0001, ADR 0006), not here.
    """

    def generate(self, *, system: str, messages: Sequence[Message]) -> str:
        """Produce a complete response."""
        ...

    def stream(self, *, system: str, messages: Sequence[Message]) -> Iterator[str]:
        """Produce a response as a stream of text chunks."""
        ...

    def decide(
        self,
        *,
        system: str,
        messages: Sequence[Message],
        schema: type[DecisionT],
    ) -> DecisionT:
        """Produce a single structured decision constrained to `schema`.

        The adapter uses schema-constrained decoding (e.g. Ollama's `format`)
        so a modest local model reliably emits valid output. Raises
        DecisionParseError if the result cannot be parsed or validated.
        """
        ...
