# Decisions: Decision Tables as Design Objects

A decision is a table of rows and conditions that returns a value, drawn in the decision designer and
called from expressions like an expression rule: `rule!CM_RouteByAmount(amount: ri!amount)`. In a
branch it is a file under `decisions/`. Read this before editing, renaming or deleting one.

## Three Things Called "Decision"

| What the user means | Object | Where it lives |
|---|---|---|
| A decision table or decision rule, drawn in the decision designer, called with `rule!` | Decision design object | `decisions/<name>.yaml` |
| Conditional branching on an exclusive or inclusive gateway in a process model | The `decision` field on an XOR or OR node | The model's file (`process-models.md`, "Gateway pattern: `decision`") |
| An older decision table object (rule subtype 2) | Legacy decision table | Not served. The site refuses it by name |

A condition inside an interface, or an `if` / `a!match` expression, is not a decision object. Use an
expression rule for that (`expressions.md`).

## What a Decision File Holds, and What You Can Change

`expression` is **generated** by the decision designer, not authored: an
`a!override_exception_appian_internal(a!with(... a!decisiondesigner_cache(...)))` wrapper, several
kilobytes long, with the rows inside it. Beside it are `inputs`, `hitPolicy`, `inputMetadata` and
`outputMetadata`. The designer derives all five from one table and keeps second copies of some inside
the expression, so they have to agree.

- **You can** change a value inside the table (an answer, a matched value), the name, the description,
  and the `allowedLabelsExpr` / `allowedValuesExpr` of an existing lookup input. The merge writes the
  file as it stands.
- **You can't** restructure the table: adding or removing an input or an output column, changing what
  a column tests, or creating a decision from nothing. That has to be done in the designer. Once it
  exists there, check the branch out again (or `rebase`) and edit values from the file.
- **The labels and values a lookup column offers are in `inputMetadata`, not in `expression`.** The
  platform moves them out on every save, so an edit made in the expression text is overwritten the next
  time the designer saves. Searching the expression for that text finds nothing.
- Each of `inputMetadata` and `outputMetadata` is replaced whole by a merge. Leaving the key out leaves
  the stored list alone; an empty list clears it. An empty `inputMetadata` is normal: it has an entry
  only for an input restricted to a lookup.
- `hitPolicy` is `UNIQUE` (exactly one row may match), `FIRST` (the first matching row wins) or
  `RULE_ORDER` (every matching row, in order, as a list). Absent means the decision has none, which is
  not the same as `UNIQUE`.

**The `versionKey` inside the expression changes on every save**, this branch's merges and the
designer's alike. The next download of a decision differs from what was merged in that argument alone,
and that difference means nothing changed.

A decision has no test cases in the branch. Test values a designer saved on the site are kept across a
merge.

## Calling and Testing a Decision

```
rule!CM_RouteByAmount(amount: ri!amount)
```

Call the decision wherever its answer is needed, with named arguments. Don't copy its rows into the
caller: the table would then exist twice and drift. `appian-dev eval` and `test` evaluate a decision
locally, from the branch's file.

A decision belongs to an application and takes that application's security, from `security.yaml` like
any other object. When one is built for an application, it comes after the constants and record types
it references, in the same step as expression rules.

## Renaming and Deleting

A rename is a change to the `name` in the decision's file, and it is safe on the site, which stores a
`rule!` reference by uuid. What doesn't follow it is the branch's other files still spelling the old
name: run `appian-dev check` over the whole branch afterwards (`confirmation-patterns.md`, Renames). A
new name is checked as the designer checks a rule name: not all digits, no spaces or special
characters, and not used by another rule or function. Deleting a decision breaks every caller, so
follow `confirmation-patterns.md` first.
