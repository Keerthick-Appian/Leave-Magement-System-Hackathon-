# The Branch and Its Files

What a branch directory holds, what an object file looks like, how to create one, and how to name a
record type's parts instead of writing their uuids. This is the part of appian-dev no other source
has, which is why its first section is the one thing to read before you start.

Everything else about the CLI is in [branch-and-cli.md](branch-and-cli.md), to look up when you reach it:
a branch's identity and child branches, each verb's detail, merging, conflicts, rebasing and the error
patterns. A verb's own `-h` comes first; that file holds what the help text cannot.

## In one screen

Read this before the first edit; the sections below are for looking up when a step reaches them.

- **Objects are files.** Read them with Read and Grep, change them with Edit. Nothing creates or updates a
  design object on the server except `merge_branch`, whose input is the file. `appian-dev check`, `lint`
  and `test` are local and touch no server. The loop is: edit → `appian-dev fmt` → `check` → `test` /
  `sail` → `merge_branch`. *How Work Happens Here*.
- **`checkout_branch` replaces local copies**, so run it at the start of a task. Over local edits it is
  refused and names them. *How Work Happens Here*.
- **A checked out file holds no uuids** — not its own, not its fields' or nodes'. Do not add any. A key
  that does take a uuid gets it from `appian-dev uuid <name or path>`; **never invent one**. *UUID
  Handling*.
- **Name a record type and its parts instead of their uuids**, and the merge resolves them:
  `'recordType!ACME Case.fields.status'` in expression text — single-quoted *inside* the value when the
  name has a space, so in YAML use a block scalar or a double-quoted scalar — and `sourceRecordTypeField:`,
  `targetRecordType:`, `fields: [owner]`, `fieldName: status` in relationships, security rules and user
  filters. Every other key that names a part takes a uuid. *Naming a Sub-Object Instead of Its UUID*.
- **Create with `appian-dev new <kind> <name> …`** — flags before the kind, several names in one call.
  The skeleton is mergeable as it stands. A file you wrote yourself is no object until
  `appian-dev new -adopt <paths>` registers it; `check` reports one that is not. *Creating a New Object*.
- **A new object is a draft with a `local-…` id** until it merges. Reference it by name where a name works,
  by its local id where a key takes an id. One `merge_branch` orders a set of drafts by what references
  what. *Drafts, local ids, and merge order*.
- **Removing an item from a record type's collection deletes it on the server**, and removing a file
  deletes the object — the merge refuses until you list the uuids in `deletes`. *Editing an Object File*.
- **Keys are sorted and indented two spaces**; `appian-dev fmt` writes that form. The YAML comment at the
  top of a file is the kind's caveats — read it, never edit it; `.devmcp/notes/<collection>.md` holds the
  rest. *The caveat header*.
- **Read-only fields and kinds** — a record type's `tableName`, `data-types/`, `data-stores/` — are in the
  files to read; `check` refuses an edit to one. *Branch Layout*, *Editing an Object File*.
- **`.devmcp/overview.yaml`, `objects.txt` and `references.json` are generated.** Read them — grep
  `objects.txt` to find an object — and never edit them. *Branch Layout*.

## Table of Contents

- [In one screen](#in-one-screen)
- [How Work Happens Here](#how-work-happens-here)
  - [The loop](#the-loop)
- [Branch Layout](#branch-layout)
  - [The caveat header](#the-caveat-header)
- [Editing an Object File](#editing-an-object-file)
- [Creating a New Object](#creating-a-new-object)
  - [A File You Wrote Yourself Has To Be Adopted](#a-file-you-wrote-yourself-has-to-be-adopted)
  - [Drafts, local ids, and merge order](#drafts-local-ids-and-merge-order)
- [Naming a Sub-Object Instead of Its UUID](#naming-a-sub-object-instead-of-its-uuid)
  - [Where a name does *not* work](#where-a-name-does-not-work)
  - [What `check` says, and what it deliberately does not](#what-check-says-and-what-it-deliberately-does-not)
  - [What a merge does with a part it cannot write yet](#what-a-merge-does-with-a-part-it-cannot-write-yet)
  - [The five limits](#the-five-limits)
- [UUID Handling](#uuid-handling)

---

## How Work Happens Here

Appian design objects live on the filesystem as YAML, checked out from an Appian server into a
**branch** directory. You read them with Read and Grep, change them with Edit, and check, run and
test them with `appian-dev`.

> **Design objects are files, and `appian-dev` is the toolchain over them.**

There is no tool that creates or updates a design object on the server, and no validate or run
tool. `merge_branch` is the create-and-update operation and the file is its input; `appian-dev
check`, `lint` and `test` are the rest.

**The branch tools** — the eight operations the local loop needs that no command spells:

| Tool | What it does |
|---|---|
| `list_branches` | The branches and connected environments. Start here: each branch's `status` says whether it can be worked in — `ready`, or `not-connected`, `not-checked-out`, `stale-local`, `not-adopted`, `identity-unreadable` — and its `fix` names what ends that state. |
| `connect_branch` | Bind a branch directory to the application it is work on, by `appUuid` or by exact `applicationName`. Changes this installation's configuration only; writes nothing to Appian. `checkout_branch` does this in passing for a branch that has no application, so reach for this one to **re-point** a branch already bound to another — which a checkout refuses to do quietly, because the files on disk would stay, describing the other application. `appian-dev branch connect` is the same operation. |
| `checkout_branch` | Pull the connected application into the branch directory as YAML. Read-only on the server. It is also the whole of *getting* an application: with a `branch` name nothing uses yet, a `dir` for it to live in and `appUuid` or `applicationName`, it registers the folder, binds it and fetches the objects in one call. For a branch already `ready` or `not-checked-out`, none of those three is needed. |
| `new_object` | Write a valid skeleton file for a new object. Nothing reaches the server until you merge. One per call; `appian-dev new <kind> <name> …` does several in one command. A file you wrote *yourself* is not an object until `appian-dev new -adopt <path>` records it — see A File You Wrote Yourself Has To Be Adopted. |
| `branch_status` | Per-object drift: edited locally, changed on the other side, both, or in sync. `against` picks the other side. |
| `diff` | Field-by-field comparison of one object's file with another side's copy. `against` picks the side; `appian-dev diff` does the same for many objects at once, offline. |
| `merge_branch` | Write locally-changed **design objects** back. `to` picks the destination: an environment, or another local branch — which is a file copy, and `appian-dev merge -to branch:<name>` does that one offline. |
| `revert_object` | Check one object out again, discarding local edits. |

Everything else in your tool list operates on the server rather than on the branch — record events,
applications, dependency answers, the server's runtime data. That is the **`appian-server` skill**.
Security and a document's bytes are not on that list: both are branch files (`security.yaml`,
`document-content/`), and a merge writes them. The distinction that matters is not command-versus-tool: it is that a
file is what the next checkout, check and merge all read, so anything expressible as a file should be
one.

### The loop

```
list_branches                      → find the branch, check its status
checkout_branch                   → get the current objects (replaces local copies)
cat .devmcp/overview.yaml           → what the application is (orientation.md)
Grep / Read                        → find what you need to change
Edit  (or appian-dev new, then Edit)
appian-dev check                   → parses, fits the schema, every name resolves
appian-dev test                    → the object's own stored cases still pass
sail load / interact               → run the page from the files on disk (local-testing.md)
appian-dev itest                   → replay the walk you recorded, on every later edit
   ↑ back to Edit as many times as it takes; none of this touches the server
branch_status                     → confirm what will be written
merge_branch                       → write it back
```

The middle of that is a loop and the end of it is not. Everything above `merge_branch` is local and
reversible, which is why it is worth making the change and running it rather than auditing it first.
`merge_branch` writes to a shared server — ask the developer before it if the change is one they
would want to see first (`confirmation-patterns.md`).

Two things to know before the first edit:

- **`checkout_branch` overwrites.** It replaces local copies with the server's current version.
  Run it at the start of a task, not in the middle of one. On a branch holding local edits it
  would replace it is **refused**, naming the objects — merge them to keep them, `rebase_branch`
  to take the server's changes into those files without losing yours, or `overwriteLocal=true` to
  replace them (the right answer for a branch checked out by an older server). A copy of each
  replaced file is kept in `.devmcp/trash/`, and the checkout names the folder. A locally created draft is never in the way: the server has no version of
  it, so no checkout touches it. Test cases ride along by default; `runtimeData=true` and
  `syncUsers=true` are opt-in and are what a local render of a record-backed or user-aware page
  needs.
- **Discovery is file search, not tool calls.** To find out whether an interface already exists,
  grep `.devmcp/objects.txt` or list the `interfaces/` directory. No pre-create tool sequence is
  required.

**Several agents working at once get a branch directory each** — that is the arrangement the whole
loop above assumes, and `SKILL.md`'s *More than one agent* states it. The mechanics are in
[branch-and-cli.md](branch-and-cli.md): *A branch from a branch* for how a child is made and what it starts from, and *Where a merge
goes* for what a `branch:` destination does and does not do. Nothing here is written for two agents
sharing one directory; `check`, `test` and a local render all read the whole of it.

## Branch Layout

```
<branch>/
  .devmcp/
    branch.yaml         what this branch is called, what it is for, where it came from
    overview.yaml       the application at a glance — read this first (orientation.md)
    objects.txt         one line per object, for anchored greps
    references.json     what references what, for the merge's ordering
    graph.json          the application graph (what references what)
    plan.yaml           your change plan, if you write one (grammar: change-planning.md)
    tours/              tours you write for the developer (tours.md)
    trash/              a copy of each object deleted by a merge
    notes/              what each kind's fields mean that its files do not say (one file per kind)
  security.yaml         who may see and edit every object: a default per kind, and the exceptions
                        (security.md)
  itests/               golden sail transcripts (*.itest)
  data/                 record rows, group memberships and users — runtime data, not YAML
  document-content/     the bytes of checked out documents
  applications/         the one application this branch is a checkout of — not a member of itself
  constants/            one YAML file per object, named <object name>.yaml
  expression-rules/
  interfaces/
  web-apis/
  record-types/
  process-models/
  integrations/
  connected-systems/
  documents/
  folders/
  groups/
  sites/
  portals/
  tempo-reports/
  decisions/
  translation-sets/
  data-types/           read-only
  data-stores/          read-only
  phq-dashboards/       read-only
  phq-reports/          read-only
  ai-skills/            no create
```

**`overview.yaml`, `objects.txt` and `references.json` are generated** — projections of the object
files, rebuilt by `appian-dev check` and by the server on every change. Read them; never edit them,
and never commit them: a hand edit is overwritten, and a committed one is a merge conflict over a
file nobody wrote. A branch checked out from another branch is given a `.gitignore` that already
excludes those three, along with `.devmcp/merge-base/` and `.devmcp/trash/`, which are byte copies of
every object.

Twenty-two kinds check out, and sixteen of those can be created locally. Objects of other kinds
(robotic tasks, AI agents) still appear in the graph, so the application reads as complete, but they
have no file — a checkout reports them as skipped.

**Four collections are read-only**, and `check` refuses an edit to one (`checkout-only-kind`), naming
the designer as where the change has to be made. Each is read-only for its own reason, and the kind's
notes say which:

- **`data-types/`** and **`data-stores/`** — appian-dev does not write these yet. The plugin can
  create and update both, but no merge sends them, so a new CDT or data store is a Designer step for
  now. A data type's identity is not a uuid either: it is the qualified name, `{namespace}LocalName`,
  the product's own identity for a data type, which `appian-dev uuid` prints like any other.
- **`phq-dashboards/`, `phq-reports/`** — the two Process HQ services expose no writer.

**`ai-skills/` is the one collection you can edit but cannot add to.** An AI skill does not live on
the Appian site at all: it is held by a service Appian runs elsewhere, and that service mints a
skill and the id of every model inside one. So there is nothing for a create to address — `new` and
adopting a stray file both refuse by name, and so does deleting one. Editing the file a checkout
brought down does work, and a merge writes it back. Three consequences to hold on to:

- The write is an **export, a patch and an import**, not a replace. A key your file does not carry
  is a key the service keeps — which is how the learned mappings, `featuresEnabled` and the role map
  survive a merge untouched.
- `models:` is matched by `id` in both directions and **no model can be added or removed**; the two
  read-only fields (`aiSkillType`, `configurationNotModelled`) are accepted by no write, and `check`
  refuses an edit to either.
- A **document extraction** skill refuses every write, including its name and description. That is
  the remote service's doing, not a gap here.

It is also the one kind whose role map **`security.yaml` does not hold** while the object has one —
the map is the remote service's, and this API neither reads nor writes it. Do not read its absence
there as "no access control", and do not read a merge as having cleared it.

File names come from the object name; if two objects share a name, a short uuid is appended.
Renaming a file does not rename the object.

**A checked out file holds no uuids**: not the object's own, and not its fields', relationships',
actions', user filters' or process model nodes'. The branch records which object each file is, and every
command reads the file with them put back. Don't add one: a new field or node has none until the
merge, and an existing one is matched by its name (a node by its `id`). To rename a field or
relationship, use `appian-dev rename` ("A rename follows the uuid", below). When you need an object's uuid for a key
that still takes one, `appian-dev uuid <name or path>` prints it.

### The caveat header

Almost every file opens with a YAML comment — "YAML comment" throughout, because an expression has
comments of its own and those are content:

```yaml
# This file does not fully describe the object:
#   - credential properties read back as the literal "********", never their real value
#   - writing "********" back is SAFE — the servlet strips masked values before merging
#
```

Read it. It holds only what acting on the file the obvious way gets wrong with nothing to tell you —
renaming a process model resets its instance name, changing a `webAddressIdentifier` moves a live
address — and often nothing at all. **Its last line points at the kind's notes**,
`.devmcp/notes/<collection>.md`: what a field means, what is absent and why. Read those when you work
with a field you are unsure of, not before every edit. A mistake the notes describe that `check` can
see — editing a read-only field, editing a read-only kind — it refuses, so you do not have to have
read them to be stopped.

The header is not part of the object and is dropped on merge; do not edit it and do not hand-copy it
into a new file. Every registered kind writes one, so a `#` at the top of a file says nothing about
whether somebody hand-edited it.

**`appian-dev fmt` writes these headers.** A file of a kind that has one gets it added — so a file
you authored yourself, or one you rewrote wholesale with an editor tool and dropped the header from,
gets it back for free. A **stale** header is replaced with the current one, silently, which is why a
header is not yours to maintain.

Any **other** YAML comment — one you typed — `fmt` refuses, naming it, and leaves the file alone: it
never strips one. So running `fmt` on a file you have commented is safe but pointless: the file stays
unformatted, `fmt` and `fmt -l` both exit 1 and keep listing it until the comment goes. Worse, the
comment is bytes in the file, so **`appian-dev diff` reports the object as changed on account of the
comment alone**. `check` reports one as `[warning parse:yaml-comment]`, naming its line — a warning,
so the object is still valid and still merges. Put the note in the commit message, or — if it belongs
to the logic — in the expression, which has comments of its own.

## Editing an Object File

The YAML keys are the API's field names, so what you know about the object model applies directly.

**SAIL is a plain field.** An interface's or rule's expression is the `expression` key, usually a
YAML block scalar:

```yaml
expression: |
  a!localVariables(
    local!total: sum(ri!amounts),
    a!textField(label: "Total", value: local!total)
  )
inputs:
  - name: amounts
    type: Number (Decimal)
    multiple: true
name: ACME_calculateTotal
```

Edit it in place. There is no separate expression file and no path parameter.

**Keys are sorted and indented two spaces.** Merge writes the file back in that canonical form, so a
merged file stays byte-comparable with a fresh checkout. Don't fight the ordering — `appian-dev fmt`
produces it on demand.

**Removing an item from a collection deletes it.** For record types, the file's `fields`,
`relationships`, `views`, `actions`, `user-filters` and `test-cases` are diffed against the server
item by item: an added item is created, a changed item updated, and **an item you delete from the
file is deleted on the server**. Deleting a field from a record type's YAML is a destructive
operation — the deletion workflow in `confirmation-patterns.md` applies to it exactly as it applies
to a delete tool.

**Removing the whole file deletes the object**, by the same rule one level up. It does not happen
behind your back: `merge_branch` refuses a merge while any tracked file is missing, lists what it
would delete, and goes ahead only when you repeat those uuids in `deletes`. It refuses separately if
something in the branch still references the target, naming the referrers, waivable with
`acknowledgeBrokenReferences`. A copy of each deleted object goes to `.devmcp/trash/` first — that
restores the YAML, not the object. `revert_object` brings a file back from the server if the removal
was a mistake.

**A draft you never merged is exempt from all of that**, because every part of it is about the
server's copy and it has none. Removing its file discards it: the next merge drops the draft entry,
reports it as `deleted` with a detail saying nothing was destroyed remotely, and refuses nothing —
so there is no uuid to put in `deletes` and no `revert_object` to undo it with. Its file was the
only copy of it.

Moving a file is **not** a delete: a file nothing claims, of the missing object's kind and under its
name, is found at its new path and reported as moved. A file moved *and* renamed carries nothing to
recognise it by, so while the branch holds a file of that kind it records no identity for, a delete of
that kind is refused, naming the file: move it back, adopt it as a new object, or remove it.

A deleted **record type** keeps its database table, rows included, and the merge's result names it.
That matters beyond tidiness: a record type created later under the same name derives the same table
name and adopts the rows still in it, so deleting one does not clear its data and recreating one is
not a clean slate.

**Read-only fields exist and are reported, not silently dropped.** A record type's `tableName`,
`dataSourceName` and `schema`; an integration's or connected system's `schema`. They are in the file
because you need to see them — a connected system's `schema` is what tells you which property keys
are legal and what values they accept — but no endpoint accepts them. `check` refuses an edit to one
(`read-only-field`), a section item's too — a field's `sourceFieldType` — and so does the merge.

**A merge reports what it could not apply.** Read-only edits, and nulls the API has no way to express
as "clear this value". Nothing is dropped quietly, so read the merge result rather than assuming it
did everything.

## Creating a New Object

```
appian-dev new interface ACME_ticketForm
appian-dev new interface ACME_applicantCard ACME_beneficiaryCard ACME_premiumSummary
appian-dev new -folder <uuid> processModel "ACME Issue Policy"
```

One line per object created, `-json` for the whole report. **Flags come before the kind; everything
after it is a name.** A name it refuses does not stop the rest, and the exit status is 1 if any was
refused — so a change needing a dozen objects is one command whose output you read back.

Kinds: `connectedSystem`, `constant`, `document`, `expressionRule`, `folder`, `group`,
`integration`, `interface`, `portal`, `processModel`, `recordType`, `site`, `webApi`. **Not an
application** — an application is the container a branch is a checkout of, and creating one happens
outside the branch (`appian-server` skill).

`new_object` is the same operation as a single tool call, for when there is no shell. Either way the
skeleton is **mergeable as it stands**: every field a create requires is filled with the documented
default. A `recordType` arrives with a one-column CDM table and a `processModel` with a Start/End
pair — edit both before merging.

Objects land in the application the branch is a checkout of, in the folder that application keeps
design objects in; `-app` and `-folder` override either. A **process model goes in the application's
process-model folder** — a content folder is refused, not ignored — and the checkout carries that
folder, so it needs no flag. A branch checked out before that was true holds none and says so;
pass `-folder` (`listProcessModelFolders`, `appian-server` skill), or check the application out
again — which is refused if that would replace local edits, so mid-task the flag is the answer. If you do pass one, pick it by the `folderType` in its file and not by its name —
`supporting-objects.md` has the four types and what each accepts. A **document needs `-folder`**
naming its document folder (the refusal lists them); a **folder** takes its parent's type and writes
it, and `-type DOCUMENT_FOLDER` (or `PROCESS_MODEL_FOLDER`) puts one where the application keeps that
type. A kind whose create takes no folder — group, record type, site, connected system, web API —
refuses `-folder`.

Two kinds need something to exist first: an `integration` needs a connected system in the branch
(an unmerged one is enough), and a `processModel` needs a group to alert on error.

A `recordType` needs one more thing decided: **which data source its table lives in**. It is filled
in from a record type the branch already has, or from the environment's only data source — but where
the environment has several, the create is **refused and lists them**, because a table lives in one
database and nothing local can pick. Pass `-datasource <uuid>` (or `dataSource` on the tool call);
`appian-dev env` lists them. The value is a uuid, not the display name the field's spelling suggests
— see `record-types.md`.

### A File You Wrote Yourself Has To Be Adopted

An object file is an object because a registry records it: `.devmcp/sync.json` for something checked
out, `.devmcp/drafts.json` for something created here. **Nothing walks the collection folders**, so a
YAML file you wrote with your own file tools is merged by nothing, compared against nothing and drawn
nowhere until the branch holds its identity:

```bash
appian-dev new -adopt sites/ACME_Policy_Admin.yaml     # mints the local id and writes it into the file
appian-dev new -adopt record-types/ACME_Policy.yaml interfaces/ACME_card.yaml    # several in one call
appian-dev new -adopt expression-rules/*.yaml interfaces/*.yaml    # after each batch: files already recorded are counted, not refused
```

Each of these then runs `check` over the files it was given — newly registered and already recorded
alike — and prints its findings, or `N objects valid.`, exiting 1 on an error; the files stay
registered either way. So no separate `check` is needed after an adopt. `-no-check` registers only.

`check` is the one verb that reads such a file, and it reports it as an **error** naming this command
— so writing the file yourself is fine and forgetting to adopt it is visible rather than silent.
Adoption keeps everything you wrote and records the draft's `local-…` id against the path, not in the
file; it writes `-app`/`-folder` only when they name somewhere other than the default: a draft naming
neither `appUuid` nor `parentFolderUuid` is created in the branch's application and its folder for the
kind (a document names its own, and a folder's file is given its parent, which the local runtime reads). A file
already carrying a `local-` id keeps that id, so anything already referencing it still resolves. Two refusals worth knowing: a file
carrying a uuid from an environment is refused, because this branch never checked that object out and
adopting it would offer to create a **second copy** of an object that exists; and a kind no route
creates (a data type) cannot be a draft at all, so check that one out instead.

`appian-dev new <kind> <name>` over a name whose unclaimed file is already sitting there is
**refused** and names the adopt, rather than writing a second file a uuid-suffix away and registering
that one — which would leave two files with one name and your work in the one nothing reads.

### Drafts, local ids, and merge order

An unmerged object has a **`localId`**, not a uuid — the server has never seen it, so it has no uuid
yet. `.devmcp/drafts.json` records which file is which draft, by path, and `check`, `status`, the
merge and the local runtime all read it from there, so the file holds no `uuid:` line (`appian-dev
uuid <path>` prints the id; a line an older `new` wrote is still honoured, and `fmt` removes it). A
draft's file moved by hand is refused, naming the path to move it back to. Reference a draft by name where a name works
(`recordType!`, `targetRecordType`), or by its `localId` where a key takes an id. A draft is an ordinary file that
`check`, `lint`, `fmt` and `test` all read. At merge time, each file's local ids are swapped for the
real uuids of drafts that have already been merged.

That makes dependency order into **merge order**, and the merge works it out:

- `merge_branch` with no uuid reads the references every changed file makes — draft to draft
  included — and dispatches each object after the objects it references.
- Then it goes round again over anything that came back with a part it could not write, and reports
  `passes`. Two means something in the set referenced something else in it both ways, which no order
  can fix; one means the order was enough.
- New record types whose summary views show interfaces that `a!recordLink` to each other are such a
  set, and the site refuses both halves of it: a view naming an interface it does not hold, and a link to
  a record type with no summary view. The merge writes those summary views first as placeholders, then
  the interfaces, then the views you wrote over the placeholders: `passes: 3`, in the one call. Don't
  stub views by hand. If an interface is refused after its placeholder went up, the record type's entry
  says the site still shows the placeholder; fix the interface and merge again.
- A link to a page of a **new** site in an email rule or a process (`a!urlForRecord(…, targetLocation:
  'site!…')`, `a!urlForSite`) usually closes a ring: the site's page shows an interface, which offers a
  record action, which starts the process, which names the site. The merge breaks it at the site: the site
  is created first without the pages that wait on the ring, the rest follows as you wrote it, and those
  pages are added once what they show exists, in the same call. A page that waits and that a link names
  goes in the create as a hidden placeholder (`visibilityExpr: =false`, showing another page's target), so
  the link has a page to name, and your page is written over it later in the call. The site's entry names
  the pages. Don't stub the link by hand. Two shapes it cannot break, and reports as a cycle saying why:
  a site whose every page waits (a site needs at least one page, and a placeholder shows a kept page's
  target), and a link to a page inside a page group that waits. The cycle's sentence says what to change
  at the site. If the site's second write fails, its entry says which pages it lacks or still shows as
  placeholders; merge again.
- A draft referencing a still-unmerged draft **outside the merge set** still fails with `merge the
  drafts it references first: <localId>`. Nothing is written for it.
- One dependency is not a reference in the text and is ordered anyway: a `GROUP` or
  `USER_OR_GROUP` constant holds its group's **name**, so nothing in its file is an id, and the
  merge resolves that name against the branch's own group files. A group and the constant naming
  it are one call. Names are matched exactly, because that is how the platform looks a group up.

So several new objects referencing each other are one call. What needs your attention is not the
order but the *membership*: an object left waiting is waiting on something you did not ask to merge.

A created object reports `outcome: created`, its new `uuid`, and the `localId` it used to have. Its
file then holds no uuid, like every checked out file: a key that takes one gets it from
`appian-dev uuid <name or path>`.

The order the sort derives, worth knowing for reading a merge result and for why a part of a file
sometimes stays behind:

1. Application (created outside the branch; makes default groups and folders)
2. Groups (additional role groups)
3. Folders (additional sub-folders)
4. Constants (reference groups, store config values)
5. Record types (with fields)
6. Record type relationships (name both ends by field name; the target record type is merged first)
7. Expression rules
8. Interfaces
9. Process models
10. Record type actions, views, filters (reference process models and interfaces)
11. Sites (reference interfaces)
12. Web APIs
13. Documents (uploaded to folders)

## Naming a Sub-Object Instead of Its UUID

A `localId` covers a whole object that does not exist yet. It does not cover the **parts inside**
one: a record type's fields and relationships get their uuids from the server when the record type
is created, so a relationship or a security rule that has to name a field had nothing to write.
That is what this mechanism is for. **In these keys you write the part's own name, and the merge
resolves it.**

| Where | Write | Instead of |
|---|---|---|
| `relationships[]` | `sourceRecordTypeField: ownerId` | `sourceRecordTypeFieldUuid` |
| `relationships[]` | `targetRecordTypeField: id` | `targetRecordTypeFieldUuid` |
| `relationships[]` | `targetRecordType: ACME Customer` — the record type, by its name | `targetRecordTypeUuid` |
| `securityRules[]`, `views[].securityRule`, `actions[].securityRule` | `fields: [owner, backupOwner]` | `fieldUuids` |
| the same three | `relationship: customer` | `relationshipUuid` |
| a rule's `conditions[]`, at any depth | `fieldName: status` | `field` |
| `user-filters[]` | `sourceField: status` | `sourceRef` |
| `user-filters[]` | `relatedRecordDisplayFieldName: customer.name` | `relatedRecordDisplayField` |
| the record type itself | `listColumnFields: [title, status]` — the record list's columns, in order; a column may also be written `'recordType!Case.fields.title'`, under either key. Only this record type's own fields: a related field cannot be a column | `listColumns` |
| any expression text | `recordType!Case.fields.status` | `recordType!{uuid}Case.fields.{uuid}status` |
| any expression text | `'site!ACME Portal.pages.home'`, `'portal!ACME Portal.pages.home'` — single-quoted, a page named by its `webAddressIdentifier` | `'site!{uuid}ACME Portal.pages.{uuid}home'` |

Three things follow, and all three are worth holding on to.

**In expression text, the name is how the branch writes it.** A checkout, a merge, a rebase and
`appian-dev fmt` all write a `recordType!` reference by name, and a `site!` or `portal!` one too
where both the site and its page can be named (a page inside a page group included), so a checked out file shows
`'recordType!Case.fields.status'`, and that is the form to write. The merge sends the uuids, and the
file keeps what you wrote, so an object you did not change still reads as unchanged afterwards. A
reference keeps its uuid only where a name cannot say which object is meant:

- two record types in this branch have the same name;
- the record type is not in this branch, such as one in an application nobody checked out;
- a name holds a dot, which the reference would read as a separator;
- a `properties` or `ui` segment, which has no name (see the limits below).

**A rename follows the uuid.** A record type or field renamed on the site arrives with a rebase, and
every file that names it is rewritten in the new name, edited files included. To rename a record
type's field or relationship here, run `appian-dev rename <record type file> <old> <new>`, which does
the same for this branch's files and keeps the item's uuid. Any other rename you make by hand is yours
to carry: a reference by the old name stops resolving, and `check` reports each one.

**A relationship's and a user filter's fields are written by name too.** A checkout, a merge, a
rebase and `appian-dev fmt` write `sourceRecordTypeField`, `targetRecordType`, `targetRecordTypeField`, `sourceField` and
`relatedRecordDisplayFieldName`, and a record list's `listColumnFields`, rather than the uuid key beside each, by the same rule as expression
text: a uuid stays only where the name cannot say which field is meant, such as a target record type
the branch does not hold. The merge sends the uuids.

**A record-level security rule is written by name too**: a checkout writes its membership `fields`
(a related one dotted through its relationship), a related-records rule's `relationship`, and each
condition's `fieldName`. A rule keeps its uuid keys only where the branch cannot name a field — a
system field such as `SYSTEM_RECORD_TYPE_USER_FIELD_username`, below — and `appian-dev uuid -parts
<record type file>` says which field or relationship a uuid there is.

**You may write either spelling, never both.** A file carrying `sourceRecordTypeField` *and*
`sourceRecordTypeFieldUuid` for the same reference is refused, not reconciled: only you know which
one you meant. So when you edit a checked out object, either leave the uuids alone or replace one
with its name. That is about the **key pairs** in the table: inside one `recordType!` reference the
forms do mix freely, one segment at a time, so appending `.fields.newField` by name to a reference
you pasted with its uuids is fine.

**In a branch whose record types have never been merged, both spellings work.** A draft's id stands
in for its uuid, so `'recordType!{local-wtlhytys7txb}IRM Issue.fields.id'` is a legal braced
reference — `check` resolves it, the local renderer renders it, and the merge rewrites the `local-…`
id to the server's uuid. The friendly form `'recordType!IRM Issue.fields.id'` resolves the same way,
and is the one to write.

**A name may reach into a related record type, by dotting through a relationship.** `fieldName:
customer.accountManager` is the account manager field of whatever record type `customer` points at,
and it resolves to that field's uuid *plus* the relationship path needed to reach it. It walks as
far as you write — `customer.region.directorId` is two hops.

### Where a name does *not* work

The table above is the whole list, and it is worth reading as an exclusion too: **every other
reference to a part of an object is a uuid, and nothing resolves a name there.** Writing one is not
an error the servlet reports — it stores or ignores the string and answers 200 — so these are worth
knowing before you write them rather than after.

- **A record type's `recordEvents` configuration** names fields and relationships on *other* record
  types (`eventUserFieldUuid`, `eventRelationshipUuid`, and ten more). None has a name form, so the
  record types it points at have to be merged first, and their parts' uuids read back with
  `appian-dev uuid -parts <record type file>`.
- **The `properties` and `ui` segments** of a `recordType!` reference — a field's `fieldMetaData` —
  as the limits below say.
- **A whole object** is a different mechanism, not this one: a draft is named by its `localId`, and
  an object that already exists on the server by its uuid, which `appian-dev uuid` prints. There is
  no name form for `parentFolderUuid`, `parentGroupUuid`, `errorAlertGroupUuid`, `connectedSystemUuid`,
  `processModelUuid`, a security rule's `groupUuids` or a page's `targetUuid` (in `security.yaml`,
  groups are named under `groups:`). A relationship's target is the exception, `targetRecordType`. Inside
  *expression text* a record type is the exception — `recordType!Name` resolves — and only there.

`check` reports a name left in one of these keys as `… is not an id at all`, since whether a string
could be an id is decidable offline. What it cannot tell you is that a uuid you invented names
nothing: read [UUID Handling](#uuid-handling).

### What `check` says, and what it deliberately does not

`appian-dev check` resolves every one of these names offline and reports the ones that are **wrong**:
a misspelling gets a finding naming the path (`securityRules[1].conditions[0].fieldName`).

A name whose owner has *never been merged* is not a finding, because it is the ordinary state of a
local-only branch — the field genuinely has no uuid yet. So a clean `check` over a brand-new record
type is not a promise that everything in it can be dispatched today; it means nothing is misspelled.

### What a merge does with a part it cannot write yet

It writes everything else and **tells you**. A part whose reference cannot be resolved yet is lifted
out of the request, left in your file, and counted in the merge result's `outstanding` — so the local
diff that remains is exactly the work still outstanding, and a later write picks it up with no further
editing. A whole `securityRules` field goes all-or-nothing (it is one value in one request, and
sending a subset would delete the rest), which is why the result talks about the field rather than
about one rule.

**Expression text is the exception, and it is refused rather than held back.** A `recordType!` name
lives in the object's own body — an interface's `expression`, a view's `uiExpr`, a node's input —
which has no second endpoint to write later. So a name pointing at a record type that has never been
merged refuses the whole merge, naming what to merge first (`record type "X" has not been created yet —
merge it first`).

**That "later write" is normally inside the same call.** A merge of several objects dispatches them in
dependency order and then goes round again over whatever came back with something outstanding, so all
three of the cases below finish in one `merge_branch` — provided the object being waited on is *in
the same merge set*. What ends a call still outstanding is a reference to something you did not ask to
be merged; merge that object too, rather than repeating the call.

Where the passes go, all measured live:

- A **new record type with row-level security** is one write. Its rules name its own fields, and the
  create runs its second pass itself.
- **Two new record types with a relationship between them** take two passes, and no ordering can
  make it one: both ends have to be declared, so each names a uuid the other's merge mints.
- A rule that reaches **through a relationship written in the same edit** is held back one pass
  further than the relationship, because the rule travels in the record type's own request while the
  relationship has its own route.
- A **record type whose view shows an interface that opens the record type's own new action** — the
  usual summary view — is created with that view held back, since the interface is not there yet;
  the interface follows once the action has its uuid, and the view is written in the pass after.
  A view, action or filter that calls a new rule or interface **by name** is held back the same way.
- A **page that links to a record type with `a!recordLink`**, where this merge writes that record
  type's views, waits for them: the site refuses a link to a record type with no summary view.

### The five limits

- A name **containing a space** — which is nearly every record type name — has to be single-quoted
  *in the expression*, exactly as the braced form always is. In YAML that means the reference cannot
  ride in a single-quoted scalar, because those quotes are YAML's and the expression never sees them:

  ```yaml
  titleExpression: 'recordType!IRM Risk Level.fields.label'
  ```

  reaches the resolver as `recordType!IRM Risk Level…`, an unquoted reference, and it stops at the
  space — `check` reports `recordType!IRM: no record type in this branch is named "IRM"`. Write it
  the way a checkout does, with the quotes inside the value:

  ```yaml
  titleExpression: rv!record['recordType!IRM Risk Level.fields.label']
  ```

  A block scalar (`|-`) or a double-quoted YAML scalar carrying `'…'` works too. A one-word record
  type name needs no quoting, which is why this only bites on real names.
- A record type, field or relationship whose **name contains a dot** cannot be written by name in
  expression text — `.` is the segment separator there. Use the braced uuid form for that one.
- The `properties` and `ui` segments of a `recordType!` reference (a field's `fieldMetaData`) have
  no name form at all. Write those with uuids.
- `fieldUuids` also accepts platform sentinels such as
  `SYSTEM_RECORD_TYPE_USER_FIELD_username`, which no name in your branch resolves to. A rule
  needing one writes `fieldUuids` — and since the two spellings cannot be mixed in one rule, it
  writes its own fields as uuids too.
- Two record types in the branch with the **same name** makes `recordType!Name` ambiguous, and it
  is refused rather than guessed. Use `recordType!{uuid}Name` for the one you mean.

## UUID Handling

**Never invent a UUID.** Not a plausible-looking one, not one from an example in these reference
files, not one from a different environment, not one from an earlier conversation.

You rarely need to hunt for one:

| Need | Where it is |
|---|---|
| An object's uuid | `appian-dev uuid <name or path>` — the file holds none |
| A record type's field or relationship uuid | you don't need one: name the field or relationship (see Naming a Sub-Object Instead of Its UUID) |
| A uuid for an object you just created | the `uuid` in the `merge_branch` result |
| A record type part's uuid, where a key stores one | `appian-dev uuid -parts <record type file>` |

`appian-dev check`'s referential layer checks this for you: a uuid nothing in the branch knows
about is reported as a finding, with the file and line. A fabricated uuid is caught before it
reaches the server.

And for a *part* of a record type — a field, a relationship — there is often no uuid to hunt for,
because the server has not minted one yet. Write the part's name and let the merge resolve it: see
Naming a Sub-Object Instead of Its UUID above.

**Platform constants** are literal strings, identical in every environment. Use them exactly as
written:

- `SYSTEM_RECORD_TYPE_USER`
- `SYSTEM_RECORD_TYPE_USER_FIELD_username`
- `SYSTEM_RECORD_TYPE_GROUP`
