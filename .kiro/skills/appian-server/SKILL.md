---
name: "appian-server"
description: "Operating on an Appian environment directly, for the state a branch's YAML files cannot hold: record event configuration, record view order, portal publishing, application membership, authoritative dependents and version history, runtime rows and group memberships, node-type and connected-system schemas, and the object kinds no checkout carries. Also creating an application, which has to exist before a branch can be checked out from it. Most of this needs the `devmcp` MCP server, which not every directory is set up with — check your tool list before promising any of it. Load alongside the `appian` skill only when a task reaches past the files — building an application from a spec, or changing one through its files, needs none of it; the `appian` skill is where editing, checking, running and merging design objects live."
---

## What This Skill Is For

The `appian` skill's premise is that design objects are files: you check out an application to a
branch directory, edit YAML, check and run it locally, and merge it back. That premise holds for
almost everything, which is why almost nothing is here.

What is here is the remainder — **state a YAML file cannot hold**, and therefore work no edit and no
merge can do:

> Ask "could this be a line in a branch file?" If yes, it belongs in the `appian` skill and doing it
> here creates drift the next merge will not see and the next checkout will silently replace. If no,
> it is here.

That is the whole boundary. It is not "command versus tool": several things in the `appian` skill's
own loop are tool calls (`checkout_branch`, `merge_branch`, `revert_object`, `diff`,
`branch_status`, `new_object`), because a branch is *got* and *given back* through the server even
though everything in between is files.

**Loading this skill does not add a tool.** Whatever your tool list already held, it still holds — so
a tool being callable is not a reason to call it, and the reason to prefer a file is that the file is
what the next checkout, check, merge and diff all read. A change made through a tool is invisible to
all four.

---

## First: Are These Tools Even Here?

**Most of this skill needs the `devmcp` MCP server, and a directory is not always set up with it.**
Two servers can be configured, and they are not the same surface:

| Server | Registered by | What it gives you |
|---|---|---|
| `appian-dev` | `appian-dev init` — always | the branch loop: `checkout_branch`, `branch_status`, `diff`, `new_object`, `revert_object`, `merge_branch`, `rebase_branch`, `connect_branch`, `list_branches`, and the two below — `push_data`, `list_renderable_pages` |
| `devmcp` | `appian-dev init -environment-tools` — only when asked for | groups 1 through 7 below, every one of them |

So **look at your tool list before you plan around any of groups 1–7.** If `configureRecordEvents` and
`listApplications` are not in it, this directory has the branch loop only, and nothing in those seven
groups is available to you *by any route*: there is no `appian-dev` subcommand for record events,
view order, portal publishing, application creation or membership, dependents, version history or
authoring schemas. The CLI does not carry them and neither does the other server.

Object security, a document's bytes and group membership are **not** in these groups any more: each
is a branch file now, written by a merge or by `push_data` — `security.yaml`; `fileContent` at a
document's creation and `document-content/` after a checkout; `appian-dev users -add-to` then
`push_data memberships=true`. The `appian` skill has each. `devmcp`'s security and document tools
still exist, and a write through them is drift the next merge will not see.

What to do then is say so, name the operation, and hand it back — the work belongs to the developer
in Appian Designer, or to an `appian-dev init -environment-tools` in this directory, which is their
call and not a thing to run for them. Do not go looking for a tool under another name, and do not
substitute a file edit for it: the reason these are here at all is that no file holds this state.

`push_data` and `list_renderable_pages` are the exception and are always present, because they are
`appian-dev`'s own. The read-only rules below apply to them either way.

---

## What Is Here, By Reason

Seven groups, each surviving for a stated reason. The reason is what to route on, because when
appian-dev grows an ability, the whole group goes.

| | Reason it is not a file | Tools |
|---|---|---|
| **1** | No local representation at all | `configureRecordEvents`, `getRecordEventsConfig`, `reorderRecordTypeViews`, `publishPortal`, `unpublishPortal` |
| **2** | A branch's rows are the application it was checked out from, and only from when it was checked out | `listRecordData` |
| **3** | A checkout can be told to skip test cases, and a branch that skipped them cannot show it | `listExpressionRuleTestCases`, `getExpressionRuleTestCase`, `listInterfaceTestCases`, `getInterfaceTestCase` |
| **4** | Kinds no checkout carries — there is no file to read instead | `listAiSkills`, `getAiSkill`, `listAgents`, `getAgent`, `listRoboticTasks`, `getRoboticTask` |
| **5** | Authoring schemas: what shape may this field take | `listProcessModelNodeTypes`, `getProcessModelNodeTypeSchema`, `listConnectedSystemTypes`, `getConnectedSystemType`, `listProcessModelFolders` |
| **6** | Application scope, and the bootstrap before any branch exists | `listApplications`, `getApplication`, `createApplication`, `updateApplication`, `addObjectsToApplication`, `listApplicationObjects` |
| **7** | Questions the environment answers authoritatively | `getObjectDependents`, `listObjectVersions`, `listFolders`, `listFolderContents`, `getDevMcpVersionInfo` |

Two more that are appian-dev's own, and belong here because they write or read the *server* rather
than the branch: **`push_data`** (make a server's runtime data match the branch's file) and
**`list_renderable_pages`** (render the environment's own copy through the proxy).

Per-task detail is in `references/server-operations.md` (groups 1, 3–7 and the proxy) and
`references/runtime-data.md` (group 2 and `push_data`).

### There is no delete tool, of any kind

Not for a design object — removing its file deletes it on the next merge, and for anything the
branch tracks the merge refuses first and makes you repeat the uuids. Not for an application — deleting one takes every member with it, so
it has to be done in Appian Designer, and the thing to do is tell the developer what the application
contains so they can decide (`references/applications.md`). Not for a row or a group member — those
are deleted by making the server agree with the branch's file, which is `push_data`, and which is
diffable and dry-runnable in a way a delete call is not.

If you are looking for a delete, the answer is one of those three, not a tool you have not found yet.

---

## Before You Reach For One Of These

Four questions, in order. Most tasks stop at the first or second.

1. **Is the object a file in a branch?** Then edit the file — `appian` skill. This includes every
   field, relationship, view *definition*, action, user filter, test case, page, node and expression.
2. **Is there a branch registered for this application at all?** `list_branches` says. If there is,
   prefer the branch for anything the branch can answer, including reading. A tool read is fine and
   costs nothing; a tool *write* to an application that has a branch is what creates drift.
3. **Is the answer already local?** `.devmcp/objects.txt` carries a `used-by:` list, and
   `branch_status data=true` says how the local rows compare to the site's. Both are cheap. Reach
   past them when you need the authoritative answer, not by default.
4. **Does this change something the developer would want to see first?** Publishing a portal,
   pushing rows and configuring record events all take effect immediately
   on the server with nothing local to review. Say what you are about to do and to what.

---

## Read-Only Environments

An environment can be registered read-only, and several of these tools then refuse. The refusal is
structural, not a permission you can work around: the server checks before it issues a request.

- **Reads work** everywhere — every `list…`/`get…` in the table above, and `checkout_branch`,
  `branch_status`, `diff` and `revert_object`.
- **Writes refuse** — `configureRecordEvents`,
  `reorderRecordTypeViews`, the two portal tools, `createApplication`, `updateApplication`,
  `addObjectsToApplication`, `push_data`, and `merge_branch`.
- **`list_renderable_pages` and the proxy need a writable environment too**, because a rendered page's
  buttons fire the real smart services. That is a deliberate decision, not an oversight: there is no
  per-button allowlist.

A read-only environment is usually production, or otherwise sensitive. When one refuses, say
which environment and which operation, and do not offer to point the same call at a different one
without asking — the environment is the developer's choice, not a parameter to vary.

---

## Interpreting a Failure

| Status | Meaning | What to do |
|---|---|---|
| 400 | The body is malformed or a value invalid — commonly an invalid enum, or a name that already exists | Read the message; it names the field |
| 401 | Credentials invalid or expired | Report it. Nothing here can re-authenticate |
| 403 | Either a read-only environment or a genuine privilege gap | Say which operation was denied, on which environment |
| 404 | A uuid does not resolve. **Never hand-edit a uuid** | Re-read it from the file or the list call that produced it |
| 409 | A uniqueness constraint, or a stated expectation the server disagreed with (`push_data`) | For `push_data`, re-run the dry run: the counts moved |
| 422 | Syntactically valid, semantically wrong — a bad relationship configuration, a cycle, a type mismatch | Fix the content; retrying is pointless |
| 429, timeout, bare 500 | Possibly transient | Retry **once**, then treat it as persistent |

**A 500 over a process-model write means "state unknown", not "rejected".** Re-read the object and
reconcile before doing anything else; assuming nothing happened is how a half-written model gets
written twice.

A record type merge is not atomic — each section goes to its own endpoint — so `(partially merged: …)`
means an earlier item landed and a later one did not. Re-sending the whole file is safe.

---

## Resource Reference Map

| When to load | Reference |
|---|---|
| Any of groups 1, 3, 4, 5, 7; and rendering the server's copy through the proxy | `references/server-operations.md` |
| Reading a site's rows, or pushing a branch's rows and group memberships back | `references/runtime-data.md` |
| Creating an application, reading its generated groups and folders, fixing its membership, or being asked to delete one | `references/applications.md` |

For **what to write** in any object — a security expression's shape, a record event's meaning, a
node type's parameters, a document's role — the domain knowledge is in the `appian` skill's
references. This skill says how to reach the server; that one says what is worth sending.
