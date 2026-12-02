"""Pre-submission expression fixups for SAIL expressions.

Applies deterministic text transformations to fix common agent mistakes
before the expression reaches the Appian parser, preventing misleading
lex/parse errors.

Current fixups:
- Auto-quote record type references with spaces in names
  (e.g., recordType!{uuid}Name With Spaces.fields.{fieldUuid}field)
- Pre-parse validation: reject record type references without UUIDs
  with a clear error message before they produce confusing lex errors
"""

import re

from fastmcp.exceptions import ToolError


# Match an unquoted record type reference with a UUID and spaces in the name.
#
# Strategy: use STRUCTURAL ANCHORS rather than character classes for the name.
# The name can contain any characters (hyphens, ampersands, slashes, doubled
# periods, etc.). We identify the name boundaries by:
#   - Start: immediately after the closing } of the RT UUID
#   - End: either a structural accessor (.[a-z]+.{uuid}) or a delimiter/operator/EOL
#
# The structural accessor pattern (.[lowercase].{) is unambiguous because {
# starts a UUID and cannot appear in a valid RT/field name.
#
# Negative lookbehind (?<!') ensures we don't match already-quoted references.
# The reference must contain at least one space to trigger (no-space refs work
# fine without quotes).

# Pattern 1: RT ref with a dotted path (.fields.{uuid}... or .relationships.{uuid}...)
# Uses structural anchors: } then name then .[a-z]+.{ to delimit the name.
_UNQUOTED_RT_REF_WITH_PATH = re.compile(
    r"""
    (?<!')                                  # not already preceded by a single quote
    (                                       # capture group 1: full reference
        recordType!\{[0-9a-fA-F\-]+\}       # recordType!{uuid}
        (?=\S*\s)                           # lookahead: name must contain at least one space
        (.+?)                               # name (lazy: any chars including specials)
        (?:                                 # dotted path chain (one or more segments)
            \.[a-z]+                         # .fields, .relationships, etc.
            \.\{[0-9a-fA-F\-]+\}            # .{uuid}
            .+?                             # field/relationship name (any chars)
        )+
    )
    (?=\s*[,)\]\}\n:;&<>=+\-*/]|\s*$)      # followed by delimiter, operator, or EOL
    """,
    re.VERBOSE,
)

# Pattern 2: Bare RT ref (no dotted path) with spaces in name.
# Terminates at delimiter/operator/EOL. Uses word-based matching since there's
# no structural anchor — only matches names composed of word chars and common
# safe special characters (but NOT operators like = < > or delimiters like ( ) , ).
_UNQUOTED_RT_REF_BARE = re.compile(
    r"""
    (?<!')                                  # not already preceded by a single quote
    (                                       # capture group 1: full reference
        recordType!\{[0-9a-fA-F\-]+\}       # recordType!{uuid}
        [A-Za-z0-9_]+                       # first word of name
        (?:\s+[A-Za-z0-9_]+)+              # one or more additional words (the space)
    )
    (?=\s*[,)\]\}\n:;&<>=+\-*/]|\s*$)      # followed by delimiter, operator, or EOL
    """,
    re.VERBOSE,
)

# Match record type references WITHOUT UUIDs (name-only).
# These can never resolve and produce confusing lex errors when the name has spaces.
# Pattern: recordType! followed by a name WITHOUT a leading {uuid}.
_NO_UUID_RT_REF = re.compile(
    r"(?<!')recordType!(?!\{)([A-Za-z0-9_]+(?:\s+[A-Za-z0-9_]+)*(?:\.fields\.[A-Za-z0-9_]+(?:\s+[A-Za-z0-9_]+)*)*)"
)


def auto_quote_record_type_refs(expression: str) -> str:
    """Wrap unquoted record type references (with spaces) in single quotes.

    This fixes a common agent mistake where the reference has the correct UUID
    and name but isn't wrapped in single quotes. Without quotes, the Appian lexer
    splits on the space and produces misleading downstream errors (e.g., "Keyword
    and non-keyword arguments must not be mixed").

    Uses two patterns:
    1. Dotted paths (recordType!{uuid}Name.fields.{uuid}field) — matched by
       structural anchors (.[a-z]+.{uuid}), handles any characters in names.
    2. Bare refs (recordType!{uuid}Name With Spaces) — matched by word class,
       limited to alphanumeric names (special chars in bare refs are ambiguous
       with operators).

    Only matches references that:
    - Have a UUID ({hex-hex-hex-hex-hex})
    - Contain at least one space in the name portion
    - Are NOT already wrapped in single quotes

    Returns the expression unchanged if no fixups are needed.
    """
    if "recordType!" not in expression:
        return expression

    # First pass: dotted paths (more specific, uses structural anchors)
    expression = _UNQUOTED_RT_REF_WITH_PATH.sub(r"'\1'", expression)
    # Second pass: bare refs (word-class based, only alphanumeric names)
    expression = _UNQUOTED_RT_REF_BARE.sub(r"'\1'", expression)
    return expression


def reject_no_uuid_record_refs(expression: str) -> None:
    """Raise a ToolError if the expression contains recordType! references without UUIDs.

    Name-only references (recordType!Name or recordType!Name.fields.fieldName) can
    never resolve. When the name contains spaces, the lexer produces misleading errors.
    This check runs pre-parse and provides a clear, actionable error message.

    Does nothing if no problematic references are found.
    """
    if "recordType!" not in expression:
        return

    matches = _NO_UUID_RT_REF.findall(expression)
    if matches:
        refs = [f"recordType!{m}" for m in matches[:3]]  # show up to 3 examples
        refs_str = ", ".join(refs)
        raise ToolError(
            f"Record type reference without UUID: {refs_str}. "
            "Use UUID-based references (e.g., 'recordType!{{uuid}}Name.fields.{{fieldUuid}}fieldName'). "
            "Call getRecordType to retrieve the correct field UUIDs."
        )
