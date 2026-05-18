"""EmbeddingPort — the text embedding model."""

from collections.abc import Sequence
from typing import Protocol, runtime_checkable


@runtime_checkable
class EmbeddingPort(Protocol):
    """The embedding model (default: nomic-embed-text via Ollama).

    The vectors it produces are a rebuildable cache over stored text (ADR 0004).
    """

    @property
    def model_id(self) -> str:
        """Stable identifier (name + version) of the model, recorded in the
        settings row so a model/vector mismatch is detectable (ADR 0004)."""
        ...

    @property
    def dimensions(self) -> int:
        """Dimensionality of the vectors this model produces."""
        ...

    def embed(self, texts: Sequence[str]) -> list[list[float]]:
        """Embed a batch of texts, returning one vector per input."""
        ...
