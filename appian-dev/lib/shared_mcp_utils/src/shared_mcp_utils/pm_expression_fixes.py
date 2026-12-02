"""Pure, LCP-free repair transforms for process-model inline SAIL expressions.

Single source of truth for the expression-string fixes the process-model path
applies. Both consumers import from here so the SAIL-authoring knowledge lives
in one place (COM-169):

- the process-model MCP (``process_model_mcp_server.tools``) applies them
  deterministically at save time, and
- the sail MCP (``sail_mcp_server.pm_expression_tools.validate_pm_expression``)
  applies the record-field a!update rewrite at draft time.

Three fixes live here:

1. ``a!update()`` string field index → full record field reference
   (``rewrite_update_indexes_in_expr``). Neither ``a!update(pv!record, "field",
   v)`` nor a bare single-quoted name resolves to the record's field; the index
   must be the full ``recordType!{uuid}Name.fields.{uuid}field`` reference.
2. Write Records "Records" input built from ``a!recordData``/``a!recordField``
   → ``={pv!x}`` (``records_input_recover``). Those are query/nonexistent
   functions; the write must be the record CDT wrapped as a list.
3. Send E-Mail paren-less BodyHTML *expression* → ``concat(...)``
   (``bodyhtml_concat_wrap``). Appian's Send E-Mail crashes on save
   (StringIndexOutOfBounds) when BodyHTML is an expression with no ``(``.

Everything here is a pure string transform: no node/dict shape, no LCP calls.
The ``a!update`` rewrite takes a ``resolve(pv_name, field_name)`` callable so
each caller owns its own record-type lookup (getRecordType) while sharing the
rewrite algorithm and the record-field reference FORMAT (``record_field_ref``).
"""

from __future__ import annotations

import re

# ── a!update() record-field index rewrite ───────────────────────────────

# The record-type typeReference PVs carry, e.g.
# "{urn:com:appian:recordtype:datatype}cec2b173-...". Strip this prefix to the
# bare record-type UUID used inside a recordType! reference.
RECORD_TYPE_URN = "{urn:com:appian:recordtype:datatype}"
A_UPDATE_RE = re.compile(r"a!update\s*\(", re.IGNORECASE)
PV_ONLY_RE = re.compile(r"^pv!([A-Za-z_][A-Za-z0-9_]*)$")


def record_field_ref(rt_uuid: str, rt_name: str, field_uuid: str, field_name: str) -> str:
    """The Appian record-field reference an a!update index must use (unquoted).

    Callers wrap it in single quotes when substituting into an expression.
    """
    return f"recordType!{{{rt_uuid}}}{rt_name}.fields.{{{field_uuid}}}{field_name}"


def pv_record_type_uuid(pv_type) -> str | None:
    """Bare record-type UUID for a PV whose type is a record typeReference."""
    if isinstance(pv_type, str) and pv_type.startswith(RECORD_TYPE_URN):
        return pv_type[len(RECORD_TYPE_URN) :].strip() or None
    return None


def split_call_args(expr: str, i: int) -> tuple[list[tuple[int, int]], int] | None:
    """Split a call's top-level argument spans.

    ``i`` points just past the opening ``(``. Returns ``(arg_spans, close_idx)``
    where each span is a ``(start, end)`` half-open range into ``expr`` and
    ``close_idx`` is the index of the matching ``)``. Respects nested
    brackets/braces/parens and single/double quoted strings so commas inside
    them don't split. Returns None if no matching ``)`` is found.
    """
    args: list[tuple[int, int]] = []
    depth = 0
    quote: str | None = None
    start = i
    n = len(expr)
    while i < n:
        c = expr[i]
        if quote:
            if c == quote:
                quote = None
        elif c in "\"'":
            quote = c
        elif c in "([{":
            depth += 1
        elif c in ")]}":
            if depth == 0:
                args.append((start, i))
                return args, i
            depth -= 1
        elif c == "," and depth == 0:
            args.append((start, i))
            start = i + 1
        i += 1
    return None


def base_pv_of_arg(expr: str, span: tuple[int, int]) -> str | None:
    """Name of the PV an a!update ``data`` argument ultimately targets.

    A bare ``pv!name`` yields that name. A nested ``a!update(...)`` (chained
    updates share one base value) descends into its own ``data`` argument. Any
    other shape — e.g. ``pv!record[...]`` indexing into a relationship, or a
    function call — returns None so we don't rewrite something we can't attribute
    to a plain record-typed PV.
    """
    arg = expr[span[0] : span[1]].strip()
    m = PV_ONLY_RE.match(arg)
    if m:
        return m.group(1)
    am = A_UPDATE_RE.match(arg)
    if am:
        parsed = split_call_args(arg, am.end())
        if parsed and parsed[0]:
            return base_pv_of_arg(arg, parsed[0][0])
    return None


def bare_field_name(arg: str) -> str | None:
    """Field name if ``arg`` is a plain string literal, else None.

    Matches a double-quoted ``"createdAt"`` or a bare single-quoted
    ``'createdAt'`` — both invalid as an a!update index on a record type. A
    proper record field reference (``'recordType!...fields....'``) is NOT a bare
    name and is left alone.
    """
    arg = arg.strip()
    if len(arg) >= 2 and arg[0] == '"' and arg[-1] == '"' and '"' not in arg[1:-1]:
        return arg[1:-1]
    if len(arg) >= 2 and arg[0] == "'" and arg[-1] == "'" and "'" not in arg[1:-1]:
        inner = arg[1:-1]
        if not inner.startswith("recordType!") and ".fields." not in inner:
            return inner
    return None


def rewrite_update_indexes_in_expr(expr: str, resolve) -> tuple[str, int]:
    """Rewrite string field indexes in ``a!update`` calls to record field refs.

    ``resolve(pv_name, field_name) -> ref_without_quotes | None`` returns the
    full ``recordType!{uuid}Name.fields.{uuid}field`` reference when ``pv_name``
    is record-typed and owns ``field_name`` (case-insensitive), else None.
    Returns ``(new_expr, count)``. Each ``a!update`` occurrence — including inner
    calls in a chain — is handled independently; the arg1 spans are disjoint, so
    edits are applied right-to-left to keep earlier offsets valid.
    """
    rewrites: list[tuple[int, int, str]] = []
    for m in A_UPDATE_RE.finditer(expr):
        parsed = split_call_args(expr, m.end())
        if not parsed:
            continue
        spans = parsed[0]
        if len(spans) < 2:
            continue
        pv_name = base_pv_of_arg(expr, spans[0])
        if not pv_name:
            continue
        arg1 = expr[spans[1][0] : spans[1][1]]
        field_name = bare_field_name(arg1)
        if not field_name:
            continue
        ref = resolve(pv_name, field_name)
        if not ref:
            continue
        lead = arg1[: len(arg1) - len(arg1.lstrip())]
        rewrites.append((spans[1][0], spans[1][1], f"{lead}'{ref}'"))
    if not rewrites:
        return expr, 0
    rewrites.sort(key=lambda r: r[0], reverse=True)
    out = expr
    for s, e, rep in rewrites:
        out = out[:s] + rep + out[e:]
    return out, len(rewrites)


# ── Write Records "Records" input recovery ──────────────────────────────

PV_REF_RE = re.compile(r"pv![A-Za-z_][A-Za-z0-9_]*")

# a!recordData is a query/read function and a!recordField is not a real function
# at all, so a Records input built from them fails the write at runtime.
INVALID_WRITE_RECORDS_FUNCS = ("a!recorddata(", "a!recordfield(")


def sole_pv_ref(expr: str) -> str | None:
    """Return the single distinct ``pv!`` reference in *expr*, else None.

    Recovering the record PV a Write Records node writes hinges on the
    expression naming exactly one PV. A lone pv! (even repeated — e.g. field
    values re-stamped from ``pv!record[...]`` many times) is unambiguous. But
    when the expression names two or more DISTINCT PVs — e.g. a field value
    reads from a form-input PV alongside the record PV — position does NOT
    reliably identify the record: picking the first match can silently repoint
    the write at the wrong PV. In that case return None so the caller declines
    rather than guesses, leaving the save to surface the real error.
    """
    distinct = set(PV_REF_RE.findall(expr))
    if len(distinct) == 1:
        return next(iter(distinct))
    return None


def records_input_recover(expr) -> str | None:
    """Recover a Write Records 'Records' input built by field-construction.

    When *expr* stamps fields inline via ``a!recordData``/``a!recordField`` and
    names exactly one distinct ``pv!``, return the corrected input ``={pv!x}``
    (the record CDT written as-is, wrapped as a list). Returns None when the
    expression is not field-construction, or when no single ``pv!`` can be
    recovered (none, or several distinct PVs) — the caller then leaves the
    expression untouched so the real error surfaces rather than guessing.
    """
    if not isinstance(expr, str):
        return None
    if not any(fn in expr.lower() for fn in INVALID_WRITE_RECORDS_FUNCS):
        return None
    pv_ref = sole_pv_ref(expr)
    if pv_ref is None:
        return None
    return "={" + pv_ref + "}"


# ── Send E-Mail BodyHTML concat-wrap ─────────────────────────────────────


def bodyhtml_concat_wrap(expr) -> str | None:
    """Wrap a paren-less Send E-Mail BodyHTML *expression* in ``concat(...)``.

    Appian's Send E-Mail smart service crashes on save (StringIndexOutOfBounds:
    it runs substring(0, indexOf("(")) on the body → -1) when BodyHTML is an
    *expression* that contains no "(" — e.g. a bare literal ``="hi"`` or a
    &-only concatenation ``="a" & pv!x & "b"``. ``concat(...)`` supplies the
    parenthesis it needs while preserving the value.

    Returns the rewritten expression (with a leading ``=``), or None when no
    change is needed — an empty/absent expression, or one that already contains
    "(". A literal ``value`` body (not an expression) is not passed here.
    """
    if not expr or "(" in expr:
        return None
    inner = expr[1:] if expr.startswith("=") else expr
    return f"=concat({inner})"
