---
name: "appian"
description: "Building Appian applications as local YAML files with the appian-dev command line. The whole local development cycle: starting or checking out a branch, orienting in an application you have not seen, editing object YAML, checking and testing objects offline, driving a rendered page with sail, recording regression transcripts, writing a tour for the developer to review, and merging back. Carries the domain knowledge neither the files nor a command's help text holds: naming conventions, relationship rules, data modeling, SAIL patterns, merge order, UUID handling. Load before editing any Appian object file. Covers record types, interfaces, expression rules, process models, sites, Web APIs, constants, groups, security, accessibility, change planning and review."
---

## What You Are Working With

Appian design objects are checked out to a branch directory as YAML, one file per object. You
read them with Read and Grep, change them with Edit, and check, run and test them with one
command: **`appian-dev`**.

> **Design objects are files, and `appian-dev` is the toolchain over them.** There is no tool
> that creates or updates a design object on the server, and no validate or run tool. Editing
> the file is that operation; the command is how you find out whether it worked.

A branch is an isolated copy of the application, checked out from one environment. Editing a file
changes nothing on the server, and the local renderer runs a page from the files on disk. So the
way to find out whether a change works is to **make it and then run it**, not to audit it
beforehand. Reading first is for knowing what to write, not for earning permission to write.

`appian-dev` is the binary this whole skill runs through. If it is not on your `PATH`, ask the developer for its
location rather than guessing; every verb takes `-C <branch dir>` when the shell is elsewhere.

**One branch directory per agent.** Several agents work at once by each having its own copy: its own
`check`, `test` and local render, and its own decision about when to merge. A second agent gets a
branch with `checkout_branch` (a new name and `dir`, the same application — independent branches) or
`appian-dev checkout -from <parent>` (a child that merges back to the parent, offline). Divide the work
by object where you can: two branches editing the same *field* of one object is the one case that
costs something, as markers at the second merge. Never put two agents in one directory — `check`,
`test` and a render read the whole of it, so each would test the other's half-finished edits.
`branch-and-cli.md` has *A branch from a branch* and *Where a merge goes*. **Before handing parts of an
application to subagents, read `parallel-build.md`**: what to stub in the parent first, and what each
subagent's brief must carry.

### Check the binary against these instructions first

**This skill is written for skill contract 28.** Run `appian-dev version` before anything else. Its
`skill contract:` line is the number to compare; its `server:` line is the build answering requests,
which a running server can hold after the binary changed (the output then names `appian-dev restart`).
`server: none running` is ordinary — every verb here except `serve` and `mcp` works offline.

**The machine may be shared.** Stop or replace the local server with `appian-dev stop` or
`appian-dev restart`, which touch only this installation's server. Never `pkill`, `killall` or `kill`
an appian-dev process, or any process you did not start: a pattern match ends other people's servers.

A **lower** number, or no `skill contract` line, means the binary predates parts of this skill, and
the mismatch looks like your file being wrong: a key documented here comes back `unknown field "…"`.
Say so and ask the developer to rebuild and reinstall; do not invent a spelling to get past it. A
**higher** number means the binary is newer: trust its error messages over this skill where they
disagree, and say which sentence looks stale. Every whole-object YAML example in these references is
checked against the schema `check` uses, so a key in a fenced example is one the reader accepts; the
prose around it is not checked that way.

### What is not in this skill

What a branch cannot write — a record type's event configuration (its file shows it, read-only), a
record view's order, a portal's published state, which objects an application contains beyond what a
merge adds, the authoritative list of what depends on an object — is a tool call against the server,
and that is the **`appian-server` skill**. Its tools come from a second MCP server (`devmcp`) not every
directory has; nothing in this skill depends on it. When your tool list has none of them, these
operations are not available in this session: tell the user which one the task needs, rather than
searching for the tool.

Four things that sound like server work are in the branch, and are done here:

- **Object security** is `security.yaml` (`references/security.md`); `diff` against the environment
  reads back what a merge wrote.
- **A document's bytes** are `fileContent` (base64) in the document's file when it is created, and
  `document-content/<entry>` after a checkout: overwrite that file and the next merge uploads it as
  the document's next version (`references/supporting-objects.md`, Documents).
- **Group membership** is the branch's data file: `appian-dev users -add-to <group> <user>`, then
  `push_data memberships=true` to make the site match.
- **Record rows** are the data file or `data/<scenario>/rows/<uuid>.csv`, pushed with
  `push_data rows=true`.

---

## How to Read This Skill

**You already know most of Appian.** Record types, relationships, SAIL layouts, the Dashboard →
Summary View → Form shape, normalization: write them the way you would. What you cannot know is how
this toolchain spells them as files and what it checks, and a short list of platform behaviours
models get wrong. Those are what this skill is for.

**Read one section before the first edit: *In one screen* at the top of
[`references/branch-basics.md`](references/branch-basics.md)** — objects as files, no uuids in them,
naming a record type's parts, creating and adopting objects, drafts. About 4k characters. The rest of
that file is looked up like every other reference, by the section a step needs.

**Everything else is looked up, by section.** A reference that opens with **In one screen** says what
most steps need in about twenty lines: read that first. Then list its headings — `grep -n '^##'
references/<file>.md` — and read the section your next step needs, with `sed -n '<from>,<to>p'`.
Do not read a reference whole to prepare, in one read or in a run of ranges: the maps below say which
section answers which question, and what you read first is carried, and paid for, by every later step.
A verb's own `appian-dev <verb> -h` comes before its section in `branch-and-cli.md`; that file holds
what the help text cannot.

### This skill's conventions

Appian doesn't require these; this skill uses them so applications come out consistent. Detail is in
the reference for each topic.

- **Names:** record types `PREFIX Entity` (singular); rules and interfaces `PREFIX_PascalCase`;
  constants `PREFIX_UPPER_SNAKE`; fields camelCase, primary key `id`, foreign keys `[entity]Id`; USER
  fields named for the role (`assignedTo`, `createdBy`) with relationship `{fieldName}User`.
  (`data-modeling.md`)
- **Value sets** such as status live in a reference table (`id`, `label`, `sortOrder`, `isActive`) with
  an integer FK and relationship; compare on the id through a constant (`cons!PREFIX_STATUS_OPEN_ID`).
  This holds in a small application too: it is what lets the app later gain reports by status, add or
  retire statuses (`isActive` is a soft delete) and rename labels without migrating data or editing every
  expression. If a value set must stay text, give each value a constant and never compare the literal.
  (`data-modeling.md` "Status and Other Managed Value Sets")
- **Relationships:** declare both sides by default. (`relationship-patterns.md`)
- **Read related data through the relationship**: `fv!row['recordType!Case.relationships.status.fields.label']`,
  never a rule or query per row; a count per row is one grouped query before the loop.
  (`sail.md`, `query-record-type-patterns.md` *Counts Per Item*)
- **A form edits one copy of the row** — `ri!case[<field>]` or `local!edit[<field>]` — and writes it
  whole; never a local per field rebuilt at save. **Pass the record**, not an `a!map` of its fields.
  (`write-records-patterns.md`, `expressions.md` *Inputs*)
- **People named by email**: query the User record type by `email`; never derive a username from the
  address. (`relationship-patterns.md` *When People Are Named by Email*)
- **Never regenerate an object that has merged**: edit its file. (`build-playbook.md` *Writing files*)
- **One record:** a read-only summary view built from display components, whose record action opens the
  create/update form. (`appian-workflow-patterns.md`, `interfaces.md`)
- **Messages** use `a!messageBanner`; empty values display as `"N/A"`; inputs always have a label, and
  icon-only buttons and links a text alternative. (`patterns/messages.md`, `accessibility-reference.md`)
- **Sample data:** don't add it unasked; say what was or wasn't added. (`record-types.md`)

### What models get wrong about Appian

Each of these was measured on a real site, and each has cost an agent a round trip. Check a draft
against them before running it.

- **`null = 1` is an error**, not false: "Cannot compare incompatible operands of type Null and type
  Number (Integer)". A typed null compares (`tointeger(null) = 1` is false). `isnull({})` is **false**
  — an empty list is not null; `a!isNullOrEmpty()` is true for both. `length(null)`, `not(null)` and
  `user(null, …)` are errors; `count(null)` is 1.
- **`and()` and `or()` short-circuit, left to right.** A guard written first protects what follows:
  `and(a!isNotNullOrEmpty(local!x), local!x.field = 1)` is safe. `references/short-circuit-patterns.md`.
- **A file upload's value is a List of Document**, even with `maxSelections: 1` and one file. Take one
  with `index(local!file, 1, null)` before `document()`, a Document field or a single-document input.
- **One smart service per click.** A button's `saveInto` cannot run `a!writeRecords` and then
  `a!startProcess`: "only one smart service per expression evaluation". Do the second in the process.
- **A save cannot live in a local**: `local!s: a!save(…)` then `saveInto: local!s` does not save. Write
  the `a!save` in the `saveInto`.
- **`processParameters` is `a!map(…)`, never `{}`** — `{}` is refused on save.
- **A query's `filters:` is a list of `a!queryFilter`, or ONE bare `a!queryLogicalExpression`** — never a
  list holding a logical expression, even a list of one. `a!queryFilter` with `operator: "="` and a null
  `value` is refused; guard it with `applyWhen`. `references/query-record-type-patterns.md`.
- **`a!urlForRecord` needs `targetLocation`**: the site page, `site!<site>.pages.<page address>`. There
  is no `recordIds` parameter.
- **`a!update` indexes a map or dictionary by field NAME** (Text), never by number, and **a record by
  its field reference** (`a!update(local!case, 'recordType!Case.fields.statusId', 2)`). A text name on
  a record fails: "must be indexed by its corresponding record type fields or relationships".
- **A record type user filter's label cannot be null and cannot use `fv!value`.** A grid shows one only
  by name: `userFilters: 'recordType!Case.filters.Status'`. `references/record-type-user-filters.md`.
- **Functions that do not exist:** `rest()` (use `ldrop(list, 1)`), `a!dateTimeValue()` (use
  `dateTime()`), `a!and()`, `map()`. `sort()` evaluates but is an undocumented internal — sort in the
  query. `regexmatch()` exists only where the Regular Expression Functions plugin is installed.
- **`a!messageBanner`'s `backgroundColor`** is `"INFO"`, `"SUCCESS"`, `"WARN"`, `"ERROR"` or a hex
  color, and a button's `style` is `"SOLID"`, `"OUTLINE"`, `"GHOST"` or `"LINK"`.
- **`contains()` is list membership, not a substring test**: `contains("a,b", ",")` is false. For text
  inside text use `find(",", "a,b") > 0`.
- **Call a rule with keyword arguments**: `rule!X(score: 1)`, not `rule!X(1)` — the site refuses a
  positional call on save (missingKeywordSyntax), and `check` reports it.
- **A record field reference cannot be built from text**: `'recordType!X.fields.rating' & fv!item` is
  not a reference. List the fields, or index the row by a field reference written out whole.
- **A test case's `expectedOutput` is an expression**: write `"4 - Frequently"` quoted, not bare text.
- **Check that a function or component exists before you use it.** Invented ones are the most common
  failure and look completely plausible; `appian-dev check` catches a name within two edits of a real
  one, and `appian-dev functions <name>` prints its signature as this site declares it.
- **An unknown keyword parameter is silently ignored** at runtime — a misspelled or invented parameter
  does nothing and raises no error. A wrong **enum value** is an error. Check names and values in
  `component-reference.md`, `function-reference.md` or `appian-dev functions -v <name>`, not from memory.
- **An untyped `{}` is a List of Variant**: `wherecontains`, `union` and `intersection` on it fail.
  Start from a typed empty list, e.g. `tointeger({})`. (`array-patterns.md`)
- **An Any Type rule input receives its argument uncast** (`{1,2}` arrives as a List of Number (Integer)),
  but one that is not passed, or passed null, is an Any Type null, and `wherecontains`, `contains` and `=`
  refuse it ("Invalid types … Any Type"). Declare the real type when you know it, or guard with
  `a!isNullOrEmpty(ri!x)` before comparing.
- **`x[i]` on a single value fails** ("Cannot index type Number (Integer) into type Number (Integer)"), and
  `index(5, 1, 0)` returns the default 0, not 5. When a value may be one item or a list, wrap it: `{x}[i]`.
- **`tointeger()` rounds** (2.7 → 3); use `floor()` to truncate. **`where()` returns positions**, so
  `index(list, where(...), {})` gets the items. **`a!match` needs `then:`** on every branch and a
  `default:`. (`function-reference.md`)
- **Saves and strings**: `save!value` can be read only inside an `a!save()` argument; to branch, put the
  `if()` inside the value. Saving refuses a local variable that is never used. `sort()` is undocumented
  and refused at save; sort in `a!pagingInfo` or with `todatasubset()`. A quote inside a string is
  doubled, `"He said ""hi"""`, not `\"`. (`validation-checkpoint.md`, `function-reference.md`)
- **Dates**: `today()` is the GMT date; `dateTime()` and `todatetime(date)` are GMT midnight;
  `datevalue()`/`todate()` parse the locale format, and an ISO string silently becomes a bad date.
  (`date-time-patterns.md`)
- **`a!queryRecordType` returns only the primary key unless you list `fields`.** `pagingInfo` is
  required; `sort` goes inside it. `.totalCount` is -1 unless you set `fetchTotalCount: true`.
  `a!selectionFields(...)` must be the whole `fields` value; add related fields through its
  `selectFields`, not beside it. A nested `a!queryLogicalExpression` goes in `logicalExpressions`; inside
  `filters` it fails with a NullPointerException (`FilterOperator.getCategory()`).
  (`query-record-type-patterns.md`)
- **`a!writeRecords` writes no record events**; use a Write Records node with event capture.
  (`record-events.md`)
- **`a!formLayout`'s title is `titleBar`** (`label` is silently dropped); it has no `instructions` or
  `titleBarSubtitle`, so put instructions in rich text at the top of `contents`. A text or paragraph
  field's limit is `characterLimit`; no component has `maxLength`. Rich text, stamp and tag
  colours are semantic names (`ACCENT`, `POSITIVE`, `NEGATIVE`, `WARN`, `SECONDARY`, ...) or hex; chart
  series colours are chart names (`RED`, `GREEN`, ...) or hex.
- **Real names**: `a!tagField` (not `a!tag`), `a!wizardStep`, `a!floatingPointField`,
  `a!styledTextEditorField`, `a!colorSchemeCustom`; `a!tabLayout` uses `selectedTab`. Icons are Font
  Awesome 4 names — look them up in `rich-text-icon-aliases.md`.
- **Grid search, refresh, record actions and user filters need record data**; with a local list,
  setting them (even to `false`) is an error. Write each `a!gridColumn` inside `a!gridField(columns: ...)`;
  one held in a local fails with "Unresolved reference(s): grid!gridLabel, fv!currentPage".
  (`components/grid-field-instructions.md`)
- **`a!headerContentLayout`'s `header` takes only `a!billboardLayout` or `a!cardLayout`** (or a list of
  them); a heading or rich text there is refused. Put a page title in a card.
- **`a!sideBySideItem` holds components, not layouts** (no cards, sections, columns or tabs inside).
  `a!paneLayout` takes two or three `a!pane()` and goes at the top level (or as the contents of a form or
  header-content layout). (`layouts/`)
- **`a!urlForRecord` requires `targetLocation`** (a site page or `"TEMPO"`). (`function-reference.md`)
- **`align` values differ by component**: rich text takes `"LEFT"`, `"CENTER"`, `"RIGHT"`; button
  arrays, grid columns and record action fields take `"START"`, `"CENTER"`, `"END"`. (`component-reference.md`)
- **A relationship is traversable only from the record type that declares it.** A USER field needs a
  MANY_TO_ONE relationship to `SYSTEM_RECORD_TYPE_USER` to reach the user's name and email.
  (`record-types.md`)
- **Pass a Group, never a group name**: `a!isUserMemberOfGroup(loggedInUser(), "Managers")` is false for
  everyone. Use a Group constant. (`security-patterns.md`)
- **Runtime access**: users need Viewer on the record types their pages query, Initiator on the process
  models they start, and Viewer on the site. Rules, interfaces and constants need no runtime grant.
  (`security.md`)
- **Hiding a page or a button is not security.** Anyone who can view a record type can open any of its
  records by address and query it, whatever the pages show. A record type the spec restricts needs row
  security, and a process that writes needs a gateway re-checking the starter's right before it writes;
  every Appian build in the bench lost requirement marks for enforcing access only in the interfaces.
  (`build-playbook.md` → *Security*)
- **Rule, constant and interface names are unique across the whole environment**, case-insensitively
  (integrations and decisions too — everything `rule!` and `cons!` resolve), not per application; the
  merge refuses one that is taken. Record type and site names need not be unique.
- **An unattended node must fill every required input** — Send E-Mail's `From` is the usual miss.
  (`process-models.md`)
- **No built-in function reads a document's contents**; only plug-ins do. Check once, then decide.
  (`supporting-objects.md`)

---

## Changing an Existing Application

The loop is six phases — start a branch, orient, edit, check and run, hand it back with a tour, merge — and
`references/change-workflow.md` is each in full: read it once, before the first edit, when the task changes an
application that already exists — and its last section before changing one that holds data on the site. Building
from a spec, `references/build-playbook.md` replaces it.

---

## Deletions and Other One-Way Changes

A delete is not testable locally and not reversible on the server. **Ask the developer before any
delete, and say what will break.** Ask for a typed `DELETE` for a record type or process model, always,
and for anything else that has dependents; an object nothing depends on gets yes/no.
Every delete waits for an explicit answer. Removing an object's file deletes the object on the next merge;
removing an item from a record type's `fields`, `relationships`, `views`, `actions`, `user-filters` or
`test-cases` deletes that item — and so does changing a field's `fieldName` or a relationship's
`relationshipName` by hand, which is a delete and a create (`check` refuses it as `item-identity`).
Rename those with `appian-dev rename <record type file> <old> <new>`. The merge refuses first and lists what it would delete — that list is
what you show the developer, not their authorization. Removing an unmerged draft's file just discards
it. **A deleted record type's table survives with every row**, and a new record type of the same name
adopts them. Renaming an object is safe on the site, but the branch's own files spell references by name, so `check` the whole branch after one, and a moved
or renamed file's `security.yaml` entry moves with it; changing a `webAddressIdentifier` moves a live address. The full workflow,
recovery, and what to say: `references/confirmation-patterns.md`.

---

## Configuration

Appian version: **26.6**. Documentation URLs use `https://docs.appian.com/suite/help/26.6/`; 26.5 has
no separate documentation. A local run answers as the release of the branch's own site
(`.devmcp/site.yaml`), whatever this says.

---

## Resource Reference Map

Each reference carries the conventions and pitfalls **the files and the command's help text cannot
express**. Look up the section a step needs; only `branch-basics.md`'s *In one screen* is read up front — and,
when building an application, `build-playbook.md` whole.

### Building an application from nothing

**Read `references/build-playbook.md` whole, before the first write.** It is the build in order — plan,
groups and constants, record types, rules, interfaces, process models, views and actions, the site,
sample data, testing and merging — with one verified file of every kind, the way to write files in
batches, and which reference to open for anything it does not cover. It is meant to be the only
reference most applications need; reach for the others by the table at its end, not up front.

**Build in one agent.** An application of a hundred or so objects is not faster split across subagents —
each re-reads the spec and this skill, and the bench runs that split took as long and cost more. For an
application several times that size, `parallel-build.md` says how to split it: stubs first, in the
parent, of everything the areas share. The exception is the final scenario walk: hand it to two or three
fresh subagents, started at once, that test and report, each within five minutes (`build-playbook.md` → *Walk the scenarios
in fresh subagents*).
Before you finish, read *What a clean `check` does not judge* in the same file.

Three things differ from editing a checked-out application:

- **Nothing is on a server, and that is fine.** Drafts carry `local-…` ids that stand in for a uuid
  everywhere, and the merge rewrites them. You never have to merge a record type to write the interface
  that uses it.
- **The database is empty.** Grids and dropdowns render blank, which is a data state, not a bug. Seed
  the lookup tables yourself — `local-testing.md` has the `sqlite3` line.
- **Write the objects that already exist elsewhere** — groups, constants and folders; nothing supplies
  a default. `references/supporting-objects.md`.

Every other reference, by phase, by what you are building and by the expression you are writing, is
listed in `references/reference-map.md`: grep it for the topic rather than reading it whole.

---

## Looking Up a Function or Component

`appian-dev functions <name …>` first: each signature as this branch's site declares it, one line, with
`-v` for every parameter and `-search <word>` to find a function by what it does. A component not in `references/component-reference.md` is in `registry/components-registry.json`
(an `exists: false` entry names the alternative). For a function's documentation, Appian's
`functions.json`:

```bash
curl -sL https://docs.appian.com/suite/help/26.6/functions.json | jq -r '.["a!queryrecordtype"]'
```

The key is the lower-cased name; fetch `https://docs.appian.com<path>` for the page. `null` means not a
documented core function (a plug-in or an internal). `appian-dev eval` on a small call shows whether the
local runtime has it, and `appian-dev eval -on remote` what the site answers — no debug rule to ship. Details: `function-reference.md` → *Looking Up a Function or Component Not Listed
Here*.

---

## Merge Order

You can write the files in any order, and **you do not have to order the merges either**:
`merge_branch` dispatches each object after the objects it references and runs a further pass over
whatever a mutual reference held back. `passes: 2` means something in the set referenced something else
both ways — the ordinary case for two new record types related to each other, where whichever goes first
has its relationship held back and written once the other exists. If `outstanding` is still above zero
after the call, the object it names is not in the merge set: merge that object too, rather than calling
again. The order the sort derives, for reading a result: `branch-basics.md` → *Drafts, local ids, and
merge order*.

---

## Common Failure Modes

These are real errors, and each names the reference that documents the rule.

**404s and failed validations from naming** — in a lookup table you are writing, the display field
is `label` and the primary key is `id`. In one you are reading, open the file: real applications use
`label`, `name`, `description` and domain-specific names about equally. `data-modeling.md`.

**Fabricated UUIDs** — silent failures and 404s. A file holds none: `appian-dev uuid <name or path>`
prints an object's, and `-parts` its fields' and relationships'. Never invent one, never add one to a
file, and never carry one across environments. `branch-basics.md`.

**`merge the drafts it references first`** — the object it points at was not in the merge set. Include
it (a `merge_branch` with no `uuid` does). `change-planning.md` for a multi-object sequence.

**A reference written twice, as a name and as a uuid** — refused, because only you know which one
was meant. Delete the one you are not using. `branch-basics.md`.

**Flat group structure with no inheritance** — permissions then have to be managed on every object by
hand. `security-patterns.md` has the hierarchy template.

**An expression that checks clean and then does nothing on screen** — checking is not running. A
`submit: true` button with no `saveInto` saves nothing, and a component whose data is empty renders as
an empty component. Drive it with `sail` (`change-workflow.md`, phase 4).

**None of these, and it looks like appian-dev's own bug** — run `appian-dev report -doing "…"
-expected "…" -ran "…" -got "…"` — all four are required, each quoted — paste the error into `-got` verbatim, attach `-object` and
`-transcript` deliberately (both can carry a customer's data), and hand the file to the developer.

---

## Universal Tips

- Look at what exists before creating — `.devmcp/overview.yaml`, `.devmcp/objects.txt`, or the branch
  directory. It is a local file read and costs nothing.
- Read an object's file before editing it; do not write a field you have not seen in context.
- Run `appian-dev check` on what you edited before moving on. It is one command and it is offline.
- Files hold no uuids. `appian-dev uuid <name or path>` prints one where a key needs it; parts are
  written by name. Never fabricate one, and never add one to a file.
- Who changed an object and when is the environment's record, not the file's: `appian-dev history <name or
  path>` lists each saved version with its author and time, newest first — or, for a folder or group,
  which keep no history, what the last checkout recorded.
- A `recordType!` reference is written **by name** in a branch file —
  `'recordType!Name.fields.fieldName'` — and the merge sends the uuid form the server stores. A file
  keeps the braced form only where a name cannot say which object is meant. `branch-basics.md`.
- A finding names its `layer`, `path`, `field` and `line`. Read it before guessing.
