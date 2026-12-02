# When to Ask the Developer

Most changes do not need a confirmation. An appian-dev branch is an isolated copy: edit the
file, validate it, run the page (`local-testing.md`), and iterate. Getting it wrong locally costs
one more turn round the loop, which is cheaper than an audit before every edit.

This file is about the changes where that is not true.

## The three reasons to stop and ask

1. **It cannot be undone.** A delete, a dropped record-type field, deleted record data.
2. **It cannot be tested locally.** Anything whose effect is on the server or in the database:
   the same deletes, a published portal, a group's membership.
3. **It is not what they asked for.** The request is genuinely ambiguous, or doing it properly
   means something bigger than the words implied.

`merge_branch` is the boundary. Before it, everything is a local file. So the question is not
"may I edit this?" but "should this reach the server without them seeing it first?"

| Change | Ask? |
|---|---|
| Editing an interface, rule, constant, site, record type definition | No. Make it, validate, run it |
| Adding a field, a view, an action, a user filter | No |
| Creating any object | No — but check the name first (collisions, below) |
| Merging a change you have tested locally | No |
| **Deleting anything** | **Yes, always** — typed or yes/no, see Deletes |
| Discarding a draft you created in this session and never merged | No — nothing exists on the server; run `appian-dev check` afterwards for anything local that pointed at it |
| **Removing a field from a record type** | **Yes** — it deletes the field, and for an Appian-managed source it drops the column and its data |
| **A breaking signature change** (removing or retyping a rule input) | **Yes** |
| Renaming | Tell them, and re-validate the branch (below) |
| Writing or deleting record data | Yes |
| Publishing or unpublishing a portal | Yes — it is public internet |
| Merging a change you could not test, on an application you do not know | Worth asking |
| A mandatory companion change (both sides of a relationship, a USER field's relationship) | No — just do it, and say you did |

---

## Deletes

Three different edits are deletions: removing an object's file, removing an item from a record
type file's `fields` / `relationships` / `views` / `actions` / `user-filters` / `test-cases`, and
a `delete…` tool where your tool list still has one.

One thing that looks like a deletion is not one: removing the file of a **draft you never merged**
destroys nothing on the server, because there is nothing of it there. The next merge discards it,
refuses nothing, and takes no `deletes` entry. Do not run the workflow below over it — steps 2 and
4 have no subject. Do check the branch afterwards, since another local file may have referenced it
by its `_local-…` id.

**The workflow, in full:**

1. **Read the object's file.** Its name and what it holds; its uuid from `appian-dev uuid <path>`.
2. **Find what points at it.** Two checks, and they see different things:
   - `merge_branch` refuses a merge with a missing tracked file, lists the uuids it would delete,
     and separately refuses a delete whose target another file in the branch still references,
     naming the referrers. That is a **text scan of this branch** — a strong pre-filter that
     misses derived edges.
   - `getObjectDependents(uuid)` (DevMCP, `appian-server` skill; the uuid from `appian-dev uuid`)
     asks the **environment**: objects outside the branch that
     reference it. Deduplicate by uuid and group by type. It reports dependents of a whole object,
     so it cannot see **field-level** dependents (what reads one record type field), **which
     parameters** a caller passes, or **hard-coded strings** such as a status value or a group name
     in text.
3. **Tell the developer what breaks**, then wait for an explicit answer. A clean dependency report
   is a reason to proceed *after* asking, not a reason to skip asking. Ask for a **typed**
   `DELETE <name>` (matching the exact name) when:
   - the object is a **record type or process model** — always, because the damage goes beyond the
     references a dependents check can see (rows left unreachable, running instances); or
   - the object **has dependents** — anything that breaks when it is gone (a rule's callers, a
     constant's references, a site using an interface).

   Otherwise — nothing depends on it and it is neither of those two kinds — a yes/no is enough. If
   they decline, stop and say the delete was cancelled.
4. **Merge with `deletes`**, repeating exactly the uuids the refusal listed. `deletes` and
   `acknowledgeBrokenReferences` take uuid lists on purpose: something you have to retype is
   something you cannot destroy by accident.

If you did not mean to remove a file, two things bring it back, and they differ in which version
arrives: `appian-dev revert <path>` writes the version this branch CHECKED OUT, offline, while
`revert_object` fetches what the site holds NOW. On a branch that has been sitting, those are different
files. Do not name it in `deletes` to make the refusal go away. `.devmcp/trash/` holds a copy of the
YAML — content recovery, not undo: it restores the YAML, not the object, its uuid, or anything that
referenced it.

An **application** is not file-deletable, and there is deliberately no tool for it. Deleting one
removes the application, not the objects in it: they stay on the site, in no application. Tell the
developer it has to be done in Designer, and say what will be left behind.

### What to say

Name the object, list what breaks grouped by kind (all of them under ten, otherwise the first ten
and a count), state the irreversible part, and ask. Do not pad it with categories that came back
empty, and do not add "manual verification required" — `getObjectDependents` checked every design
object (its blind spots are the three above, not other object types).

```
Deleting record type "IRM Issue" (uuid …8fd2) would break:

  Interfaces (3):        IRM_IssueDashboard, IRM_ReviewForm, IRM_AdminList
  Expression rules (1):  IRM_QR_GetIssues
  Its own views (2) and actions (1) go with it.

The database table IRM_ISSUE and all 1,431 rows stay behind. A record type created
later under this name lands on that same table and adopts those rows.

To confirm, type: DELETE IRM Issue
```

If nothing references it, say that — "no design object references this" — and still ask: typed for
a record type or process model, `Delete it? (yes/no)` for anything else.

### Per-kind facts worth saying out loud

- **Record type** — the Appian metadata goes; the **database table and every row stay**. The
  merge's result names the table. A new record type under the same name derives the same table
  name and adopts the old rows, so deleting one is not a way to clear its data.
- **Record type field** — on an Appian-managed source, the column and its data go with it. This
  is the most destructive edit that looks like a one-line YAML change.
- **Constant** — referenced as `cons!NAME`, by name. Every expression using it breaks, and
  nothing updates automatically.
- **Expression rule** — referenced as `rule!Name`, by name; callers get "Unknown rule" at
  runtime, not at merge time. If it has many callers, offer the alternative: mark it deprecated,
  build the replacement, migrate callers, delete last.
- **Process model** — running instances exist and are not visible in the file.
- **Group** — group names are global; members and child groups are not in the file.
- **Application** — not file-deletable, and deliberately no tool. It has to be done in Designer, and
  it removes the application only: its objects stay on the site, in no application. Do not substitute
  deleting its objects one at a time.

### Breaking a signature

Removing a rule input, changing an input's type, or changing what a rule returns breaks every
caller with no automatic update. Treat it as a delete: find the callers, show the current and
proposed signatures side by side, and ask. Adding an *optional* input is not a breaking change.

---

## Renames

A rename is a change to the object's `name` in its file. Three things to know:

- **References in the branch's own files are spelled by name** — `rule!Name`, `cons!NAME` — so
  after renaming, run `appian-dev check` over the **whole branch** and fix what the `resolution`
  layer reports. The rename itself is not the risk; the files still holding the old spelling are.
- **On the site, a rename is safe.** Appian stores `rule!`, `cons!`, `recordType!` and group
  references by uuid (a group by its integer id) and displays the current name, so every object
  type — constants included — can be renamed without breaking what references it there. What never
  follows a rename is **text that mentions the old name**: a string, a comment, a hard-coded value.
- **Check the new name is free** first (Name Collisions, below — a rule-namespace name is unique in
  the whole environment).
- **A record type's field or relationship is renamed with `appian-dev rename <record type file> <old>
  <new>`**, never by editing its `fieldName` or `relationshipName`: the merge would read that as a
  delete and a create, which on a synced record type drops the column and its data. `check` refuses
  the hand edit (`item-identity`). The verb rewrites every reference to it in the branch.
- **Renaming or moving an object's file**: its `security.yaml` entry is keyed by the path, so move the
  entry too — `check` refuses an entry naming no object (`security-entry-without-object`). And while a
  file of some kind holds no identity the branch records — a file moved and renamed by hand — a delete
  of that kind is refused, naming the file: move it back, adopt it, or remove it.

An address is not a name. A site's or page's `webAddressIdentifier` is where it is served:
changing one moves a running page and breaks every link to it. Treat that as a change to ask
about, not a rename.

---

## Name Collisions

Before creating a named object, look at what exists. One file per object, named after the object,
so a directory listing *is* the name list — `ls record-types/`, `ls interfaces/`, and so on. It is
a local file read; there is no reason to skip it.

**Scope.** A branch holds one application, so those directories tell you about *this*
application. Applications group objects; they are not namespaces:

- **Record type and site names do not have to be unique** — two record types, or two sites, can share
  a name, in one application or across two, so a same-named one elsewhere is not a collision. Inside a
  branch, two record types of one name make a by-name `recordType!` reference ambiguous, which `check`
  refuses. A site's `webAddressIdentifier` is unique, because it is an address. A record type's fields,
  relationships, views and actions are named within their record type (a relationship name also cannot
  match a field name on the same record type).
- **Rules, constants, interfaces, integrations and decisions** share one namespace across the
  whole environment, case-insensitively, because `rule!` and `cons!` resolve by name. `CM_GetCase`
  in another application blocks `cm_getcase` here, and that application has no file in this
  branch. This is why every such name carries the application prefix; the merge refuses a name an
  object outside the branch already holds — take that back to the developer.
- `listApplications()` is the global list for applications themselves.

**Groups are the exception.** Group names are global, and a group elsewhere in the environment has
no file here — you cannot see it. Creating one whose name already exists is refused outright:
`validationError` with `Group already exists with name: <name>`. Treat that as the collision check
the directory could not perform, and take it back to the developer rather than renaming around it.

**What counts as a collision:**

| Comparison | Verdict |
|---|---|
| `PM Status` vs `PM Status` | collision |
| `PM Status` vs `pm status` | collision |
| `PM Status` vs `PM Case Status` | possible — one name is a subset of the other |
| `PM Status` vs `PM Priority` | possible — same prefix, both lookup types |
| `PM Status` vs `CM Status` | not a collision; different application prefix. Proceed |

On an exact or case-insensitive match, stop and ask whether to use the existing object. On a
possible collision, say which existing object it resembles and why, and let them decide in one
question — do not present a numbered menu of three options for something they can answer in a
word.

---

## What to Do Without Asking

Where the domain rules say a change is mandatory, make it and report it. Asking permission to
follow a requirement turns one decision into two.

- **A USER field** gets a MANY_TO_ONE relationship to SYSTEM_RECORD_TYPE_USER named
  `{fieldName}User`, or the record type cannot reach the user's name or email. Add it
  (`relationship-patterns.md`).
- **Both sides of a relationship** — MANY_TO_ONE from the FK side, ONE_TO_MANY back — in the two
  files. This is a house convention, not a platform requirement: a relationship is traversable only
  from the record type that declares it. Add both.
- **A database-backed record type gets an INTEGER primary key named `id`.** Appian requires only
  that a primary key exists; the name `id` is a house convention so every FK and relationship reads
  the same way.
- **An application's default objects** (Administrators and Users groups, default rule, document
  and process-model folders) already exist; read them from `groups/` and `folders/` rather than
  creating duplicates.

Say what you did in one line: "Added the MANY_TO_ONE relationship `assignedToUser` to the User
record type, so the record type can reach the user's name and email." Not a question.

**Do not ask what you can safely infer.** "Create a Case record type" names it `Case`. "Delete
the field" with exactly one field means that field. "Add X to it" right after creating an object
means that object. Ask when there are genuinely several candidates — two record types just
created and "add sample data" — and ask once, naming them.

---

## Object-Specific Detail

| Object Type | Reference | What it adds |
|---|---|---|
| Record Types | `references/record-types.md` | Field, relationship, view and action dependency checks |
| Expression Rules | `references/expression-rules.md` | What calls a rule |
| Applications | `references/applications.md` | Contained objects, cascade impact |
| Process Models | `references/process-models.md` | Node dependencies, active instances |
| Groups | `references/security-patterns.md` "Managing Groups" | Members, child groups, constants, the alternatives to offer |
