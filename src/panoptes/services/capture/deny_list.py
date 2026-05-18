"""The Deny-list — apps and windows Panoptes refuses to capture."""

from collections.abc import Iterable


class DenyList:
    """Matches window metadata against the set of apps and windows Panoptes
    refuses to capture — password managers, banking, and anything the user
    adds (CONTEXT.md).

    A denied window is discarded before it is ever grabbed, so its pixels never
    enter memory.
    """

    def __init__(
        self, app_names: Iterable[str], title_patterns: Iterable[str]
    ) -> None:
        self._app_names = frozenset(app_names)
        self._title_patterns = tuple(title_patterns)

    def is_denied(self, app_name: str, window_title: str) -> bool:
        """Whether a window matches the Deny-list and must not be captured."""
        raise NotImplementedError
