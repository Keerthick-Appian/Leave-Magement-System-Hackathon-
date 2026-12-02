# Expression Rules: The Object File and Its Test Cases

An expression rule's branch file and its saved test cases. Rule design — when to extract a rule,
naming, inputs, outputs, testing, breaking changes and pitfalls — is in `expressions.md`
"Expression Rule Design".

## The Object File

`expression-rules/CM_GetFullName.yaml`, after `new_object` and your edits:

```yaml
name: CM_GetFullName
description: Returns full name by concatenating first and last name with a space.
inputs:
  - description: Person's first name
    name: firstName
    type: Text
  - description: Person's last name
    name: lastName
    type: Text
expression: |-
  ri!firstName & " " & ri!lastName
```

- `name` (required) — `PREFIX_PascalCase` (see `expressions.md` "Naming"), and what callers write as
  `rule!CM_GetFullName`
- `description` (optional but recommended) — what the rule returns
- `inputs` (optional) — rule input parameters. These are also what types the `ri!` bindings when the
  expression is validated, so an input that is missing here makes its `ri!` reference an error
- `expression` (optional) — the expression body. A block scalar (`|-`) holds it exactly, with no
  quoting or escaping; write it with no leading `=`, which the server neither needs nor uses
- no `uuid`: neither a checked out file nor a draft's holds one (`appian-dev uuid <name>` prints it, a
  draft's `local-…` id included); do not write one yourself

Keys come back as above: `name`, `description` and `inputs` first, the rest in alphabetical order,
and `expression` last, 2-space indented. Write in any order; `appian-dev fmt` and the next merge
normalize it.

## Rule Inputs

Each input needs:
- `name` — camelCase; it becomes the `ri!` reference in the body
- `type` — the type's **display name**, as a checkout writes it: `Text`, `Number (Integer)`,
  `Number (Decimal)`, `Boolean`, `Date`, `Date and Time`, `Time`, `User`, `Group` — not the internal
  `INTEGER`. A list is the type with `multiple: true` beside it, not a list type. A record type is
  `recordType!<name>`, e.g. `type: recordType!CM Case`.
- `description` (optional) — shown beside the input in the designer. An input with none has no
  `description` key.

## Expression Body

- Reference inputs with `ri!` and the exact input name.
- Call other rules with named inputs: `rule!CM_GetFullName(firstName: "Jane", lastName: "Doe")`,
  `rule!CM_IsEligibleForEscalation(caseRecord: rv!record)`.
- Reference constants: `cons!CM_STATUS_OPEN_ID`.
- Reference record types by name in a branch file — `'recordType!Case.fields.statusId'` — and the merge
  qualifies it with uuids; the UUID-qualified form is what is stored and the only form the server itself
  accepts (`expressions.md` "Record Type References").

## Test Cases

Test cases save a set of inputs (and optionally expected outputs) against an expression rule so it can
be re-run to verify the rule behaves correctly. Write them for a rule with non-trivial logic; skip them
for trivial one-liners.

**They are part of the rule's file.** A `test-cases:` list in `expression-rules/<name>.yaml`, which a
checkout brings back and a merge writes back — so adding, editing and removing a case are ordinary
edits, and `appian-dev test <path>` runs them offline. That makes a rule that is not on any page
testable, which is otherwise the hardest thing here to get an answer out of.

```yaml
test-cases:
  - name: Full name from both parts
    assertionType: EXPECTED_OUTPUT
    expectedOutput: Ada Lovelace
    inputs:
      - name: firstName
        value: Ada
      - name: lastName
        value: Lovelace
```

A case's `name` is optional in Appian and genuinely often absent; a nameless case is identified by its
position among the object's other nameless ones. A case carries no uuid in the file: the
server rotates the one it keeps, and the **name** is its identity.

Input `value`s are literals as text: `02142` for a zip, `yyyy-MM-dd` for a date, `yyyy-MM-dd HH:mm:ss`
for a datetime, `HH:mm:ss` for a time. A case's inputs carry no type, so the server stores each value
as an expression, and a case read back from it says so: a datetime reads as
`fn!datetime(2026, 4, 22, 2, 30, 0, 0)` rather than as a timestamp.

### Assertion Types

There are three modes — choose based on how much you want to verify:

- **NO_ERRORS** (default) — passes if the rule evaluates without throwing. Use when you just want to confirm the rule runs cleanly with a given set of inputs.
- **EXPECTED_OUTPUT** — passes if the rule's return value matches an expected value. Use when you know the exact output for a given input.
- **RESULT_ASSERTIONS** — passes if a custom SAIL expression over the result returns true. Use for range checks, contains checks, or other conditions that can't be expressed as a single equality.

Prefer EXPECTED_OUTPUT or RESULT_ASSERTIONS where you can state the answer. NO_ERRORS proves the rule
runs, which is worth having and is not the same as proving it is right.

### Running Them

`appian-dev test expression-rules/<name>.yaml` runs the cases offline, against the file on disk, so
nothing has to reach the server while you fix the rule or its cases; the merge takes the cases up with
the rule. A fourth verdict exists besides pass, fail and error: **not run**, and it is not a pass. When
that is what you get, `-on remote` runs the environment's own copy, which is usually the answer.
