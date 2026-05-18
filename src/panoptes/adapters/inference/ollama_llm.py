"""OllamaInference — the InferencePort implementation over a local Ollama
server running Qwen2.5-14B."""

from collections.abc import Iterator, Sequence

from panoptes.domain.conversation import Message
from panoptes.domain.ports.inference import DecisionT


class OllamaInference:
    """Implements InferencePort by calling a local Ollama server.

    decide() uses Ollama's schema-constrained `format` option so a modest
    local model reliably emits valid structured output (ADR 0006).
    """

    def __init__(self, *, host: str, model: str) -> None:
        self._host = host
        self._model = model

    def generate(self, *, system: str, messages: Sequence[Message]) -> str:
        raise NotImplementedError

    def stream(self, *, system: str, messages: Sequence[Message]) -> Iterator[str]:
        raise NotImplementedError

    def decide(
        self,
        *,
        system: str,
        messages: Sequence[Message],
        schema: type[DecisionT],
    ) -> DecisionT:
        raise NotImplementedError
