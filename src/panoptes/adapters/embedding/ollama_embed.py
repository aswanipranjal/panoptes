"""OllamaEmbedding — the EmbeddingPort implementation over a local Ollama
server running nomic-embed-text."""

from collections.abc import Sequence


class OllamaEmbedding:
    """Implements EmbeddingPort by calling a local Ollama server. The vectors
    it produces are a rebuildable cache over stored text (ADR 0004)."""

    def __init__(self, *, host: str, model: str) -> None:
        self._host = host
        self._model = model

    @property
    def model_id(self) -> str:
        raise NotImplementedError

    @property
    def dimensions(self) -> int:
        raise NotImplementedError

    def embed(self, texts: Sequence[str]) -> list[list[float]]:
        raise NotImplementedError
