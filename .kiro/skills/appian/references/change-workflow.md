# Changing an Application: the Six Phases

The loop for a change to an application that already exists: start a branch, orient, edit, check and run,
hand it back with a tour, merge. Read it once, before the first edit. Building an application from a spec
is `build-playbook.md` instead, which covers the same loop for a build.

## 1. Start a branch

- **An application that already exists:** `list_branches`, then `checkout_branch`. A branch whose
  `status` is not `ready` names its `fix`; none of those states is a request to hand back. If nothing
  here is a branch for that application yet, it is still one call — a `branch` name nothing uses, a
  `dir`, and the application (`appUuid`, or `applicationName`). A checkout replaces local copies, so
  run it at the start of a task; over local edits it is refused and names them (`merge_branch`,
  `rebase_branch` or `overwriteLocal=true` are the three answers).
- **From a branch already checked out:** `appian-dev checkout -from <branch> -name <new>` — a copy
  beside it, offline, that merges back to the branch it came from. Read its `-take` flag before using it
  on a branch with unmerged work. `branch-and-cli.md` → *A branch from a branch*.
- **From scratch:** the application is created outside any branch — in appian-dev's web interface, or
  `createApplication` in the `appian-server` skill — and `checkout_branch` with its uuid, a `branch`
  name and a `dir` is the rest.

`appian-dev branch` says which environment or branch this work is compared against and where it
merges back to; one call at the start. **On a branch that has been sitting, `rebase_branch` first**:
it advances the merge base to what the origin holds now, keeping your work, so somebody else's change
stops reading as a conflict. `checkout_branch` takes test cases by default; `runtimeData=true` fills
the branch's `data/` store with the site's rows, which a local render of a record-backed page reads.

## 2. Orient

`.devmcp/overview.yaml` is about seventy lines — size, counts by type, entry points, the central record
types — and is the first read. `.devmcp/objects.txt` is one line per object, for anchored greps.
`references/orientation.md` goes from "the developer named a feature" to the files.

## 3. Edit

Edit the YAML. **Write a batch of files, then register them in one call**: several files per command
with quoted heredocs, then `appian-dev new -adopt <paths>`, which records each one as a draft, adds a process
model's alert group, then checks them as `check <paths>` would (`build-playbook.md` → *Writing files*).
A draft needs no `appUuid` or `parentFolderUuid`: one naming neither is created in the branch's
application. `appian-dev new <kind>
<name> [<name> …]` writes skeletons instead, for a kind whose shape you have not seen; the `new_object`
tool does one. A new object is a **draft** with a `local-…` id until it is merged; neither its file nor
a checked out file holds a uuid line — `check`, the merge and the local runtime read it from the branch's
records by the file's path, and `appian-dev uuid <name>` prints it. You do not have to wait for a uuid to write what points at it: record types,
their fields and relationships are referenced **by name** in relationships, security rules and
expression text, and the merge resolves each.
`branch-basics.md` → *Naming a Sub-Object Instead of Its UUID*.

## 4. Check it, run it, then pin it

Cheapest first; everything except `-on <environment>` is offline.

| | What it answers | When |
|---|---|---|
| `appian-dev check` | Does the file parse, fit the API's schema, and does every id, rule, constant and function name resolve? Does an edit add design guidance or a save-time error the site refuses? | After each batch of edits, over the batch. Exit 1 on an error |
| `appian-dev lint` | What would Appian's designer have said — an unread input, a missing domain prefix, a badly scoped variable? | Before handing a change over |
| `appian-dev test` | Do the object's own stored test cases still pass? | For a rule or interface with cases |
| `appian-dev test <path>` | Does a process model, a record type's views, actions and row security, or a site's every page *run*? | `-input` names a model's process variables, `-row` a record type's row |
| `appian-dev test -adhoc` | Does a rule or interface run over values you name? | For a draft, or for an answer rather than a verdict |
| `appian-dev test -print` | What value did the case actually produce? | When a pass is not enough |
| `sail load <site> <page>` | Does the page actually work — does the grid fill, does the button save? | Once the file holds together. This is the step that finds a wrong change |

`sail` is **its own binary**, pointed at the local renderer with `sail login
"$BASE/api/branches/<Branch>/live"`; `/live/as/<user>` renders as that user, so a role gate can be
driven from both sides. **Every local evaluation names an account.** **A `sail` session's writes are
real** — rows, runs and pauses stay in the branch's data — and `appian-dev checkpoint` / `restore` are
the undo. Then **pin what you drove**: `appian-dev itest` replays a recorded sail session locally on every
later edit (`-update` records it), and `-coverage` with `appian-dev coverage` says what the runs reached.
All of it: `references/local-testing.md`.

Checking is not running. A clean check over a broken interface is the normal case: an expression whose
names all resolve can still render an empty component or save nothing. Rungs 1–4 and the edit are a loop,
and nothing in it reaches the server. `references/validation-checkpoint.md` says what to do with each
class of finding. `appian-dev diff` shows what you changed against the checked-out version, offline.

## 5. Hand it back with a tour

Write `.devmcp/tours/<name>.yaml` and hand over a link: the developer is walked through the objects on
the branch's map with your sentence beside each one. `appian-dev tour` checks it offline.
`references/tours.md`.

## 6. Merge

`merge_branch` writes the design back. Everything before it is local and reversible; the merge is
neither. Ask the developer first if the change is one they would want to see before it lands —
`references/confirmation-patterns.md` says which those are.

**An environment may be configured so that only a person merges to it, and that is the default.** There,
merging to the environment answers 403: report what you changed, say it is ready, and ask the developer
to press Merge in the web interface. Everything else, including `merge_branch` with `to=branch:<name>`
(a file copy to another local branch, offline and reversible), works as usual.

**Merge a finished piece of work, not a question.** A merge is the slowest step and the only one you
cannot take back:

- **Not to get a uuid** — name the part instead (phase 3).
- **Not to see whether the site accepts it** — `check` reports what a save refuses. A merge refusing
  something `check` passed is a gap in `check`: report it with what the merge said.
- **Not to see how it behaves, where it runs locally** — pages, process models and rules evaluate with
  the site's semantics, and stop to name what they do not implement.

What a local pass does not prove: the people and memberships are the branch's own, integrations and
plugin smart services were answered by a mock you wrote, a Send E-Mail node sends nothing, and the
datatype number `typeof()` prints for a record row is local. Try those on the site after the merge, with
`appian-dev test -on <environment>` or `sail` against it.

Read what the merge reported: `outstanding` is how many parts of an object stayed local, and `created`
alone does not mean all of the file went out. A `conflict` on an object you never touched means the
branch is behind — `rebase_branch`, then merge again. `branch-and-cli.md` → *Merging, Conflicts, and
Drift*; `references/change-review.md` for what a merge proves.

## Changing an application that already holds data

The site has rows and people the branch does not, and every step above can pass over the wrong ones.

- **The branch's rows are not the site's.** A branch holds whatever its last checkout fetched — often
  the builder's sample rows. Before testing a change against existing data, take the site's:
  `checkout_branch runtimeData=true syncUsers=true` at the start, before your first edit (over local
  edits it is refused). `branch_status data=true` says how far apart the two are. A `push_data` dry run
  that would delete hundreds of rows is that gap, not your change: never push sample rows over a live site.
- **Add a field rather than reuse one, and rename only with `appian-dev rename`.** Every existing row
  holds null in a new field, so each expression reading it has to handle null
  (`null-safety-patterns.md`). A rename keeps the field's uuid, so the merge sends a rename and the column
  keeps its data. Editing `fieldName` by hand drops the column (`record-types.md` → *Field Configuration*).
- **Backfilling a new field is runtime data.** Merge the field, set its values in the refreshed rows
  (`data/default/rows/<uuid>.csv` or the data file), and run `push_data` (`appian-server` skill) with
  `rows=true recordTypes=[<uuid>] dryRun=true`. The plan should show updates and no deletes. Then push. A push mirrors the whole table,
  so from rows you did not refresh it would delete every site row they lack.
- **A new group's members are runtime data too.** The group's file holds none. Add them with
  `appian-dev users -add-to "<group>" <user>` (real site accounts, from `syncUsers`), merge the group,
  then run `push_data memberships=true groups=[<uuid>]` with `dryRun=true` first. Until the group is
  merged, a push skips it.
- **An object your account cannot see or write is a request for access, not a fork.** When a merge is
  refused for permission, or a role map names a group the account cannot read, ask the developer for a
  role on the object or a place in the group. Don't copy it to a new object you can write, and don't
  rewrite its `security.yaml` entry: the copy is a second implementation the application keeps, and the
  security is what its users get.
- **A GROUP constant whose `value` is a number** is a group your account cannot see: the site gave back
  the group's id because it could not read the group's name. Leave the value as checked out — a merge
  sends no value while it is unchanged, so the site keeps its group, and `check` does not judge it. A
  merge that names the group instead fails with `Group not found`, because the account cannot find it
  either. Ask for access.
