"""Sensitive data redaction for logs."""

import re
from typing import Any

# Default redaction patterns
_DEFAULT_PATTERNS: list[tuple[re.Pattern, str]] = [
    (re.compile(r"Authorization:\s*.+", re.IGNORECASE), "Authorization: [REDACTED]"),
    (re.compile(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"), "[EMAIL_REDACTED]"),
    (re.compile(r"eyJ[A-Za-z0-9_-]+\.eyJ[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+"), "[TOKEN_REDACTED]"),
    (re.compile(r'"(password|passwd|secret)":\s*"[^"]*"', re.IGNORECASE), r'"\1": "[REDACTED]"'),
    (re.compile(r'"(api_key|apikey|api-key)":\s*"[^"]*"', re.IGNORECASE), r'"\1": "[REDACTED]"'),
]

_custom_patterns: list[tuple[re.Pattern, str]] = []

# Headers whose *values* must never be logged. Matched case-insensitively on the
# header name, because the values are opaque (session cookies, API keys, Basic
# credentials) and the string patterns above cannot recognise them.
_SENSITIVE_HEADERS = frozenset(
    {
        "authorization",
        "proxy-authorization",
        "cookie",
        "set-cookie",
        "x-api-key",
    }
)

# Suffixes that mark a header as sensitive (e.g. "x-csrf-token", "x-hub-secret").
_SENSITIVE_HEADER_SUFFIXES = ("-token", "-secret")

REDACTED = "[REDACTED]"


def add_redact_pattern(pattern: str, replacement: str) -> None:
    """Add a custom redaction pattern."""
    _custom_patterns.append((re.compile(pattern), replacement))


def redact(value: Any) -> Any:
    """Redact sensitive data from a value."""
    if not isinstance(value, str):
        return value

    result = value
    for pattern, replacement in _DEFAULT_PATTERNS + _custom_patterns:
        result = pattern.sub(replacement, result)
    return result


def is_sensitive_header(name: str) -> bool:
    """Return True when a header's value must not be logged."""
    lowered = name.lower()
    return lowered in _SENSITIVE_HEADERS or lowered.endswith(_SENSITIVE_HEADER_SUFFIXES)


def redact_headers(headers: dict[str, str]) -> dict[str, str]:
    """Redact sensitive header values by name, and scrub the rest by pattern.

    Header values are opaque strings (bearer tokens, session cookies, API keys),
    so name-based redaction is the only reliable way to keep them out of logs.
    """
    return {name: REDACTED if is_sensitive_header(name) else redact(value) for name, value in headers.items()}
