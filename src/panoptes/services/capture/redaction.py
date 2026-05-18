"""Redaction — scrubbing structured secrets from captured text."""


def redact(content: str) -> str:
    """Replace structured secret-shaped text (API keys, tokens, card numbers)
    with typed placeholders, before a Snapshot's content is stored.

    A safety net behind the Deny-list. It does not detect passwords (no
    detectable shape) or PII such as emails and phone numbers. See CONTEXT.md.
    """
    raise NotImplementedError
