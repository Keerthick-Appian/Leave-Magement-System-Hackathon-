# Validating a Change

`appian-dev check` checks an object file before it reaches the server. It is fast, entirely
offline, and it changes nothing — so run it after any edit to an expression, and again over the
whole branch before a multi-object merge.

It answers **is this file coherent and does every name in it point at something**. It does not
answer whether the change works, and it does not run anything; for that, `appian-dev test` (a
rule's stored cases) or the local renderer (`local-testing.md`).

```
appian-dev check                              # the whole branch
appian-dev check expression-rules/ACME_calc.yaml
appian-dev check 'ACME_*.yaml'                # a glob, or a collection: `interfaces`
```

Add `-C <dir>` when the shell is not inside the branch directory. Name one file to check one
object; check the whole branch before a merge — a reference you broke *elsewhere* shows up there
and not in the file you edited.

---

## What Gets Checked, and From What

Five layers, all decided locally:

| Layer | Question | Decided from |
|---|---|---|
| `parse` | Is the file valid YAML? | the file |
| `shape` | Right fields, right types, required fields present? | the API schema |
| `structure` | Does a process model's flow hold together — every node reachable and left, every output stored in a variable of the right type? | Appian's own modeler validation, ported |
| `referential` | Does what it points at exist? | the branch's files and its checked out graph |
| `resolution` | Does every rule and constant an expression names exist, and is every function name spelled like one Appian ships? | a static walk of the parse tree |

**Nothing is evaluated.** Resolution walks the whole tree, including the branches an evaluation
would have skipped, and never enters a called rule's body. That is what makes it worth trusting:
a broken rule is reported against the rule that is broken, not against the fifty rules that call
it, and a finding does not depend on which branch some set of inputs happens to take.

**`ri!` references are read from the file's own `inputs`.** Do **not** rewrite an expression to
get it to pass — no substituting `local!` for `ri!`, no wrapping the body in `a!localVariables()`
with test values. You would be checking something other than what you are about to merge.

### What it does not check

- **Whether a function exists.** A plugin function is real, installed, and in no list a local
  check can hold, so an unrecognised name is an `unknown` and not an error. What *is* caught is
  narrower: a name that is a near miss for a function Appian documents is an error, because that
  is a misspelling rather than an absence — `a!gridFild()` is reported with `did you mean
  a!gridField?`. An invented name that resembles nothing is still only an unknown, so look up a function you are
  not sure about (`appian-dev functions <name>`, or `function-reference.md`) before you
  write it.
- **Types.** Nothing is evaluated, so nothing can notice Text where Number belongs.
- **Most of Appian's design guidance.** That is `appian-dev lint`, a separate verb because most of
  it is advice. It is the check that catches `ri!nope` on a rule declaring no such input, as a
  warning. The exception is an **expression rule's or interface's own expression**: the site refuses
  to save one that adds any guidance at all — an unused local, a rule with several inputs called
  positionally, a keyword its function does not have — so `check` reports what your edit added there
  as an error (`refused-guidance`). Guidance the checked out copy already had is not reported, since
  the site refuses only what a write adds.
- **A process model's node inputs.** `check` and `lint` read every *other* expression in a file, not
  just the object's own `expression`: a record type's `titleExpression`, its views' `nameExpr` /
  `uiExpr` / `visibilityExpr`, its custom fields and user filters, a record action's `contextExpr`, a
  process model's gateway conditions and notification recipients, a site or portal page's
  `visibilityExpr`. A finding names the field it is in, so `views[2].uiExpr` and `titleExpression`
  are told apart. What is left out is a node's `inputs[].expression` and `customInputs[].expression`,
  because a value there is an expression when it starts with `=` and a literal string otherwise, and
  the file does not say which was meant. The `referential` layer still sees any *uuid* inside those,
  because it scans the whole file.
- **Any *result*.** Checking is not running, with one exception: the site **evaluates** every rule
  and interface it is asked to save, and refuses one whose evaluation raises an error. So `check`
  evaluates each rule and interface your next merge would write the same way (`evaluation:on-save`):
  with the **default test case's** input values, which the merge sends for that evaluation, and every
  other input null. A rule that is only correct for real inputs — a query filter over `ri!id` with
  `=`, say — needs either a null guard or a default test case with the inputs it is meant for. The
  site evaluates over **its** rows, so `check` evaluates twice: over this branch's rows, and over empty
  tables, which is what a first deploy meets — a rule that reads `.data[1]` of a query, or compares a
  list its rows return, has to hold when the query answers nothing. It checks only that nothing raises; for a value, drive the page, or `appian-dev test <path>` — it
  evaluates the files on disk, so it needs no merge.

### The evaluation blind spot

The save's evaluation, and so `evaluation:on-save`, runs only the branches that are active under the
default test case's inputs. A component that fails *every* time its branch renders — a missing required
parameter, say — passes `check` and the merge if that branch is inactive under those inputs, then
fails the first time a user reaches it. Parse and resolution do not catch it either: it is a valid
call to a function that exists. The branches that usually stay closed under null inputs:

- **Create vs. update** — one interface driven by an `isUpdate` flag.
- **`showWhen` / `if()` sections** — shown only when a status, role or record value is set.
- **Edit-mode toggles** — sections that switch to input components when an edit flag is true.
- **Components fed by a record input** — a grid or dropdown whose data depends on `ri!record`.

Open them with inputs that take those branches: `appian-dev test -input isUpdate=true
interfaces/<file>.yaml`, or a stored case per combination. `test`'s summary lists every component
"no case drew", which is the list of branches still unexercised (`local-testing.md`, *What a `test`
pass is worth*). An interface whose whole tree renders under the default inputs needs nothing more.

---

## Reading the Answer

Findings are grouped by the object they are in: the file once as a heading, then one line per
finding — `  <line>: [severity check] message` — so the output can be grepped or filtered by
severity and by check. Clean:

```
1 object valid.
```

A finding:

```
expression-rules/ZZ_Demo.yaml
  5: [error reference:rule] rule!ZZ_NotThere names no rule, interface or integration in this branch — check the spelling, or check out the application that owns it
9 objects invalid: 1 error, 2 unknown.
```

The object's path is on the heading and **not** on the finding line. The bracket is the severity and
then the check — the layer, plus the individual check after a colon where the layer runs more than
one (`reference:rule`, `reference:no-such-object`, `shape:field-type`, `expression:syntax`,
`arity`, `structure:exit-flow`, and the platform's own key for a guidance finding).

A finding in the object's **own** expression names no field, as above. One anywhere else carries the
path that places it — `views[2].uiExpr`, `user-filters[0].expression`, `titleExpression`,
`nodes[2].data.inputs[0].expression` — which is what tells one view's finding from another's.

A finding says **what this object has**, and stops. What the check decides, what the finding costs
at runtime and how to clear it are the same sentences for every finding the check makes, so they are
not repeated onto each line — they are what **`-explain <check>`** prints. So a design or guidance
line is short (`ri!carrierId is declared and never used`) and the way forward is one command away;
a `check` finding whose check has no catalogue entry still carries its own remedy inline.

Three severities:

- **`error`** — a merge would fail, or would not do what the file says. Exit status 1.
- **`warning`** — legal but probably a mistake.
- **`unknown`** — could not be decided *here*. Not a pass and not a failure: read it. The two
  common ones are an id or a rule belonging to an application nobody checked out, and a reference
  the object already carried before you edited it (nothing says your edit broke it).

All three are listed by default. What a default run caps is a check that **repeats**: five of it are
listed and the rest are counted, by check, with its own total and how much of the branch it is over.
`-all` lifts the cap and does nothing else.

```
15 more findings not listed; each check's repeats are capped at 5 — re-run with -all for all of them.
  [unknown reference:unseeable-object] 5 of 20 listed, in 2 objects
    whether a reference addresses an object of a kind this branch cannot enumerate
```

A finding this branch introduced is marked **`[new]`**, and that is the only provenance marker on a
line: one the object's checked out copy also had carries nothing, because on a real branch that is
almost every finding. **`-new`** lists the marked ones only and narrows the exit status to match — a
stale branch's inherited errors are not your change, and failing over them makes the flag useless in
the loop it is for. Nothing is hidden: the withheld line counts them and names the flag to drop.

Where the two copies could not be compared at all the answer is neither, so that population is
counted once after the summary rather than left to read as somebody else's:

```
[new] marks a finding this branch caused; unanswered for 2 findings whose checked out copy could not be compared.
```

`lint` spells `-new` and `-all` the same way.

After the summary come the **abstentions** — a check that could not run at all, which is not a
finding about any object and so appears in neither the list nor the counts. Three lines per check:
what it is and over what, what it decides, and one object to open.

```
not checked [function]: 3 calls in 2 objects: queryfile, zzsomepluginfunction
  whether a called name is a function at all
  e.g. expression-rules/ZZ_Demo.yaml
What a check decides, the way forward, and why it abstained: appian-dev check -explain <check>
```

That is the normal state of a branch using a plugin, and it is not something to fix. It matters
when the name is one you just wrote: the line is saying nothing checked it, so if it is a typo that
resembles nothing, only running the expression will tell you.

**`-explain <check>`** answers for one check or several: what it decides, how many findings it made
in this branch and in how many objects, the check's own prose — the consequence and the way forward,
which is the part no longer on the finding lines — and, where it abstained, why and over which
names. It is per-check and the longest thing either verb prints, which is why it is a flag rather
than part of the listing. Comma-separate several, or `-explain all`; the check is named as it reads
in the brackets, with or without its layer (`unusedRuleInput` and `guidance:unusedRuleInput` both
work). It replaces the listing rather than adding to it, and prints every name the check skipped
rather than the five the abstention block samples:

```
appian-dev check -explain function
appian-dev lint -explain unrecognizedKeyword,missingDomain

[unusedRuleInput] whether a declared rule input is ever referenced
  reported 24 findings in 5 objects here
  Unused rule input: A rule input is not referenced in the object definition. If you do not intend
    to use the rule input, Appian recommends removing it. Unused rule inputs can complicate
    comprehension and maintainability.
```

A check that neither fired nor abstained still answers — it says what it decides and that it found
nothing and withheld nothing — so a silent `-explain` means the name was misspelled, and it says
that too.

**`-list`** is the other direction: every check the build runs, whether or not this branch has
anything to say about it, printed as the question each one decides under the heading its findings are
bracketed with. It reads no branch, so it answers from anywhere and cannot fail.

```
appian-dev check -list      # the 71 validity checks, by layer
appian-dev lint -list       # the guidance and design checks, with Appian's level and whose check it is
appian-dev fmt -list        # fmt's one check and the four answers it can give about a file

71 checks in 6 layers, each listed as the question it decides and the severity it reports when the
answer is the wrong one. A run that reports no finding has asked every one of them, of everything in
the branch it applies to, and found nothing.

parse
  error   unparseable                 whether an object's file is YAML at all
  error   unresolved-conflict         whether a file still carries the markers of a merge conflict nobody resolved
  warning yaml-comment                whether a file carries a YAML comment somebody typed, which nothing reads
```

Reach for it after a **clean** run, which is the one output that says nothing about what was asked:
a `check` that printed `9 objects valid.` is not distinguishable, from the output alone, from a
`check` that has none of this implemented. The three listings are disjoint — a key in one is in
neither of the others — so "not in `check -list`" is not "not checked anywhere".

`-json` prints the whole report, findings included:

```json
{
  "objects": 1,
  "findings": [
    {
      "uuid": "local-1",
      "path": "expression-rules/ZZ_Demo.yaml",
      "field": "expression",
      "line": 5,
      "layer": "resolution",
      "severity": "error",
      "message": "rule!ZZ_NotThere names no rule, interface or integration in this branch — check the spelling, or check out the application that owns it",
      "rule": "rule"
    }
  ]
}
```

Exit status is 0 for no errors, 1 for errors, 2 if the check could not run at all — so it can gate
a script, and a 2 is never mistaken for a clean result.

---

## Fixing by Layer

Every finding names its layer, path, field and line. Use them; the finding says where.

**`parse`** — the YAML, not the SAIL. Broken indentation, a block scalar (`expression: |`) whose
body is not indented under it, a tab, or a `#`/colon-space inside an unquoted scalar. SAIL
parentheses and braces cannot break YAML inside a block scalar, so a `parse` finding is always
about the file's structure.

**`shape`** — a misspelled or invented key, a wrong type (a string where a list belongs), or a
required field missing on a new object. The message lists the fields the kind does accept. Check
against a checked out object of the same kind; `new_object` pre-fills what a create needs.

**`referential`** —

- `error`: a uuid nothing in the branch or its application knows about — fabricated, or from
  another environment
- `error`: a `_local-…` draft id with no matching draft; the draft was renamed or deleted out from
  under the reference
- `warning`: an unresolved id inside a `/* … */` comment — nothing evaluates it
- `unknown`: an id naming a kind this branch cannot fully see, so its existence is unanswerable
  rather than wrong

Fix by finding the real value: `appian-dev uuid <name or path>` prints it. Never substitute a
plausible uuid.

**`resolution`** — a name in an expression that this branch cannot account for. Three kinds:

| Kind | Cause | Fix |
|---|---|---|
| `resolution:rule` | `rule!X` where no rule, interface or integration named `X` is in the branch | Check the spelling; grep for the name; check out the application that owns it |
| `resolution:constant` | `cons!X` where no such constant is in the branch | Same |
| `resolution:arity` | A positional `rule!X(a, b)` passing a different number of arguments than `X` declares inputs | Pass every input, or call by name: `rule!X(a: …, b: …)` |

An expression the parser could not read at all comes back `unknown [resolution]` with the syntax
error in the message — the references were not resolved because there was no tree to walk. Fix the
syntax and re-run; the finding after that is the real one.

### Common messages

| Layer | Message | Cause | Fix |
|---|---|---|---|
| `parse` | "could not find expected ':'", "found character that cannot start any token" | Block scalar body not indented, or a tab | Re-indent under `expression: \|` with spaces |
| `shape` | "unknown field 'x' for a …; allowed: …" | Misspelled or invented key | Use one of the fields it lists |
| `shape` | "a new … needs one of appUuid or parentFolderUuid to say where it goes; this branch records no application…" | The branch has no application to place a draft in | Check the application out, or name `appUuid:` |
| `referential` | "… is not an object in this branch or its application" | Fabricated uuid, or one from another environment | `appian-dev uuid <name>` prints the real one |
| `referential` | "… is a local draft id with no matching draft" | The draft was renamed or deleted | Point at the current `localId`, or restore the draft |
| `resolution` | "… names no rule, interface or integration in this branch" | Typo, or the object is in an application nobody checked out | Fix the spelling, or say so |
| `resolution` | "… is called with 2 arguments but declares 1 input" | Positional call, wrong count | Pass all of them, or call by name |
| `resolution` | "the expression could not be parsed here" | Unbalanced parenthesis or bracket | Balance the delimiters |

### Messages the site refuses a save with

`check` reports these as `refused-guidance` or `evaluation:on-save`, in the site's own words, and a merge
reports the same text if one gets past it:

| Message | Cause | Fix |
|---|---|---|
| "Missing Keyword Syntax … rule!X" | A rule called with positional arguments: `rule!X(43, "Yes")` | Name every argument: `rule!X(score: 43, answer: "Yes")`, in every `rule!` call |
| "Unrecognized Keyword … sort" (or any keyword) | A parameter the function does not have, e.g. `sort:` directly on `a!queryRecordType` | Check the signature (`appian-dev functions <name>`); `sort` goes inside `a!pagingInfo` |
| "Unused Local Variables" | A `local!` nothing reads, often left behind by an edit | Delete the local, or use it |
| "Incorrectly Scoped Variable … save!value" | `save!value` read outside an `a!save()` argument, e.g. in an `if()` that picks which save to run | Read `save!value` only inside `a!save(target, value)`. To branch, put the `if()` inside the value: `a!save(local!end, if(a!isNullOrEmpty(save!value), local!start + 21, save!value))` |
| "Contains Undocumented Function" | An internal function such as `sort()` | Use the documented alternative in `function-reference.md` |
| "Unresolved reference(s): fv!x" | A function variable the function does not provide | Look up the function's `fv!` names; `a!writeRecords` gives `fv!recordsUpdated` in `onSuccess` and `fv!error` in `onError` |
| "A header content layout has an invalid value for "header". Header must be null, a billboard, a card, or a list of billboards or cards. Received MultiColumnLayout." | `a!headerContentLayout`'s `header` given an `a!columnsLayout` | Wrap the columns in an `a!cardLayout`, or move them into `contents` (`layouts/header-content-layout-instructions.md`, *Header Parameter*) |
| "a!queryFilter … When the value of operator is "=" value must not be null", or an identifier that "cannot be null" | The save evaluates with null inputs, unless a default test case supplies them | Give each variable filter `applyWhen: a!isNotNullOrEmpty(...)`, and guard `a!queryRecordByIdentifier` with `if(a!isNullOrEmpty(ri!id), null, ...)`. The guard is correct at runtime too |

### Warnings about what an expression costs in queries

Three `structure` warnings say an expression works but runs queries it does not need. Each is reported
only where the cheaper reading is certain, so fix it in the same pass rather than leaving it — a page
that queries once per row is slow for every user who opens it. None blocks a merge.

| Check | What it found | Fix |
|---|---|---|
| `query-per-item-over-relationship` | A query run once per item of an `a!forEach` or grid row, reading the single related record a `MANY_TO_ONE` or `ONE_TO_ONE` relationship of the item's record type already joins to — directly, or through a rule called with the item's field | Read it through the relationship, `fv!item['recordType!X Answer.relationships.question.fields.text']`, and select those references in the query that reads the items (`query-record-type-patterns.md`); a grid's `a!recordData` fetches them itself |
| `query-per-item-over-one-to-many` | A query run once per item reading the item's rows over a `ONE_TO_MANY` relationship, to count them, test for one, sum or average a field, or read the first or at most 100 of them | Count or aggregate with one query grouped by the join field before the loop (`a!aggregationFields` with `a!grouping` on it, filtered `in` the items' values); over a grid of the record type's own data, ask for an aggregation custom record field — only the record type designer can make one. For rows, read the relationship with `a!relatedRecordData(relationship: …, limit: …, sort: …)` in the query that reads the items |
| `user-from-text-field` | `user()` or `touser()` given a record field declared `TEXT`, so the record type holds usernames as text | Make the field `fieldType: USER` and give it the relationship to the User record type (`relationship-patterns.md`, *USER Field Relationships*); read the user's fields through it |

If two or three passes do not clear a finding, stop editing and say what you have: the findings
with layer, path and line, and what you tried. The file is local and nothing is broken on the
server, so a stall is a question, not a failure.

---

## Then Merge

`merge_branch` runs these same layers before writing, so a green `check` is not overturned locally.
The server checks what no local layer can — the functions exist, the types work — which is why a
`validationError` outcome is still possible on a file that checked clean.

```
merge_branch { branch: "acme", uuid: "<uuid or localId>" }
```

Omit `uuid` to merge everything locally changed. Read the per-object outcome:

- `merged` — done.
- `created` — a draft became a real object. The result carries the new `uuid`, which its file will not hold; `appian-dev uuid` prints it later.
- `validationError` — the server rejected it for something no local layer could see. The message
  says why; fix the file and merge again, never retry unchanged.
- `conflict` — the server's copy also changed. `diff` with `attribute=true`, then merge,
  `force`, or `revert_object`.
- `error` — could not be attempted. `merge the drafts it references first: <localId>` means the named
  draft was not in this merge set; include it, rather than repeating the call.

Two more fields say whether anything is left: `outstanding` counts the parts of an object that stayed
in the local file, and `passes` says how many rounds the call took. Read `outstanding`, not the
wording of `detail`.

A merge that reports an error partway through has already written whatever came before it in the
same call. That is the reason to check first: not that the merge is unchecked, but that its check
happens too late to be free.
