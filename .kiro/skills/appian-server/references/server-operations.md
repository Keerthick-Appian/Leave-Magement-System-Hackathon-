# Server Operations

Per-task detail for the state a branch file cannot hold. Every section names *why* the operation is
here, because when that reason stops being true the operation moves to the `appian` skill and this
section goes away.

## Table of Contents

- [Moved into the branch: object security and document bytes](#moved-into-the-branch-object-security-and-document-bytes)
- [1. Record events](#1-record-events)
- [1. Record view order](#1-record-view-order)
- [1. Portal publishing](#1-portal-publishing)
- [3. Test cases on the server](#3-test-cases-on-the-server)
- [4. Kinds no checkout carries](#4-kinds-no-checkout-carries)
- [5. Authoring schemas](#5-authoring-schemas)
- [7. Dependents, versions and folders](#7-dependents-versions-and-folders)
- [Rendering the server's own copy](#rendering-the-servers-own-copy)
- [Diagnosing the surface itself](#diagnosing-the-surface-itself)

---

## Moved into the branch: object security and document bytes

Both were here because no branch file held them, and both are branch files now, so they are the
`appian` skill's:

- **Object security** is `security.yaml` (`appian` skill, `security.md`). A merge writes each object's
  role map, and `diff` against the environment reads back what the site holds.
- **A document's bytes** are `fileContent` (base64, any bytes) when the document is created, and
  `document-content/<entry>` after a checkout: overwrite the file and the next merge uploads it as the
  document's next version (`appian` skill, `supporting-objects.md`).

`getObjectSecurity`, `updateObjectSecurity`, `uploadDocument` and `replaceDocumentContent` still exist on
`devmcp`, and a write through one is a change the branch does not know about: the next checkout replaces
it, and the next merge may undo it.

---

## 1. Record events

**Why it is here:** record events are not one of a record type file's sections
(`fields`/`relationships`/`views`/`actions`/`user-filters`), so they are unreachable from the file.
The gap is one configuration bit — the four record types it creates are ordinary record types that
check out like any other.

```
getRecordEventsConfig(uuid)
configureRecordEvents(uuid, appUuid, eventTypes?, versionId?)
```

`configureRecordEvents` is **one-time setup**, and it does a lot: it creates four supporting record
types (Event History, Event Type Lookup, Reply Thread, Subscriber), wires the relationships, copies
security from the base record type, and persists the configuration. A 409 means it is already
configured — read it with `getRecordEventsConfig` rather than trying again.

`eventTypes` are past-tense business milestones — "Created Order", "Approved Application", "Shipped
Order". Not generic recurring operations: "Updated" is the shape to avoid. Aim for events that happen
about once per record, in a knowable order, because that is what makes the history worth mining.

After setup, event types are **rows** in the record type named by
`eventTypeLookupRecordTypeUuid`. Managing them is `push_data` (`runtime-data.md`) or a row read, not a
second configure call.

**`eventTypes` in the read distinguishes two answers:** an empty list means the lookup holds no rows;
**null** means its names could not be read at all — the lookup is not visible, the configuration names
no field of it, or the query failed. Do not report a null as "this record type has no event types".

What the four types are for, and what a record event history is worth, are in the `appian` skill's
`record-events.md`.

---

## 1. Record view order

**Why it is here:** view order is preserved on read but **never re-applied on merge**. Reordering the
`views` items in a record type's file is silently not performed — the file will show your order and the
server will keep its own.

```
reorderRecordTypeViews(uuid, urlStubs, versionId?)
```

`urlStubs` must list **every** existing view's `urlStub`, in the order you want. A partial list is
rejected. Summary is always pinned first regardless of where you put it.

Views have no uuid in this API — `urlStub` is the identity — so read the stubs from the record type's
file rather than inventing them.

---

## 1. Portal publishing

**Why it is here:** `publish` is *dropped* on read, because the server changes it with nobody writing
(a portal republishes itself). A file carrying it would turn every later merge into a refusal. So a
published state is not something a branch file can express in either direction.

```
publishPortal(uuid, versionId)
unpublishPortal(uuid, versionId)
```

Pass `versionId` from the portal's current state so you are publishing the configuration you looked at.

**`publishPortal` is asynchronous.** A success means the publish was *requested*. Check `completed`:
when it is false, the returned `publish` block is the state at the moment the request was accepted,
not the outcome. Read the portal again to find out whether it worked — `publish.published` becomes
true, or `publish.error` explains the failure. Allow about a minute for a small portal. Do not report
a portal as published on the strength of the call returning.

**`unpublishPortal` is synchronous** and final when it returns. It takes the public address offline
immediately, breaking existing links and bookmarks, and clears `shouldPublish` so nothing
re-publishes it. The design object is untouched and can be published again.

Publishing puts pages on the public internet and unpublishing breaks live links. **Confirm with the
developer before either**, and name the portal.

---

## 3. Test cases on the server

**Why it is here:** a test case round-trips through the object's own YAML now — a merge writes an
edited, added or removed case back, a nameless one included — and `checkout_branch` takes test cases
by default. So writing one is a file edit, and only the reads survive.

They survive for one state: a branch checked out with `testCases=false`, or from a deployment with the
feature off. There, a merge deliberately leaves the section alone rather than re-creating it, so the
files cannot distinguish **an object with no cases** from **an object whose cases were not
checked out**. Both read as empty.

```
listExpressionRuleTestCases(uuid) / getExpressionRuleTestCase(...)
listInterfaceTestCases(uuid)      / getInterfaceTestCase(...)
```

Use them to answer "does the server have cases for this that I cannot see". Checking out again with test
cases on is the fix, and the better one — then `appian-dev test` runs them offline.

There is deliberately **no write**. A remote-only case in a branch whose files cannot hold it is
exactly the drift this split exists to prevent: the next merge would not see it and the next checkout
would silently replace it.

To *run* cases, `appian-dev test` (`appian` skill) — `-on remote` proxies to the same server routes
through the session that already exists, and `-on both` runs each case twice and reports the worse
verdict.

---

## 4. Kinds no checkout carries

**Why it is here:** there is no local file to read instead. Read-only, and that is all there is.

```
listAiSkills(…)     / getAiSkill(uuid)
listAgents(…)       / getAgent(uuid)
listRoboticTasks(…) / getRoboticTask(uuid)
```

These appear in an application and in a branch's graph as nodes **with no file**, so the application
reads as complete while the object is unreachable from the files. A checkout reports them as skipped —
worth saying out loud when you report on an application that has them, because "not in the branch"
and "not in the application" look identical otherwise.

An object of another kind can reference one of these, and that reference resolves against the graph,
so a `check` will not complain about it.

---

## 5. Authoring schemas

**Why it is here:** a skeleton tells you the fields exist; nothing local enumerates the *values* they
may take.

```
listProcessModelNodeTypes()
getProcessModelNodeTypeSchema(nodeType)
listConnectedSystemTypes()
getConnectedSystemType(type)
listProcessModelFolders(…)
```

Read these **before hand-writing** a process model node or a connected system, not after a merge has
rejected one. A node type's schema names its parameters and their types, which is the difference
between writing a Write Records node and guessing at one.

`listProcessModelFolders` is here for a duller reason: process models live in PM folders, which are
not content folders and are not enumerated locally, and creating a process model requires a folder.

---

## 7. Dependents, versions and folders

```
getObjectDependents(object)
listObjectVersions(uuid, limit=50, offset=0)
listFolders(appUuid, query?, folderType?, limit, offset)
listFolderContents(uuid)
```

### `getObjectDependents` — the authoritative blast radius

**Why it is here:** the local answer is a text scan. `.devmcp/objects.txt`'s `used-by:` covers this
application, misses objects in applications nobody checked out, and **misses derived edges**. It is a
strong pre-filter and not an authority.

Its one parameter is named `object` rather than `uuid` because it takes either a design object UUID
**or a fully-qualified data type name in braces** — `{urn:com:appian:types:MyApp}OrderItem`. A data
type has no UUID, so that is the only way to ask what uses one, and a reader who believes the
parameter is a UUID never finds it.

`getObjectDependents` returns, per dependent, its `uuid`, `type`, `name` and a **`breadcrumb`** — the
path to where the reference actually occurs, e.g. `My Interface > Local Variables > myConstant`. The
breadcrumb is the valuable part: it says *where* in the dependent object to look, which is what turns
an impact list into work you can do.

Call it **before any delete**, and before renaming anything an expression can name. Report the count
and the breadcrumbs, not just the count.

### `listObjectVersions`

For the occasional "show me the history" or "look at an older version", not for routine reads —
metadata only, no object bodies, newest first.

Version chains are unbounded, and a frequently-edited object can have tens of thousands. `offset`
counts back from the current version, so the default page is the 50 most recent. Compare
`offset + len(versions)` against `total` to see whether older versions remain, and only page further
back when you actually need them.

### `listFolders` / `listFolderContents`

Folder placement has local HTTP routes but no local tool. `listFolders` is scoped by `appUuid` and
filterable by `folderType`; `listFolderContents` lists one folder. Useful for finding a
`parentFolderUuid` you do not already have in a file — check the branch's `folders/` first, since
that is free.

---

## Rendering the server's own copy

```
list_renderable_pages(branch, environment?)
```

Lists the branch's site pages with, for each one, the Appian host, the page's two URL stubs, and a
ready-made url that renders it **through the appian-dev server**. Then you can drive it — click
buttons, fill fields, read what a user would see.

**This renders the environment's own copy, not the files on disk.** So it answers "what does the
current application do", never "does my edit work". For an unmerged change, the local renderer and
`sail` are the answer (`appian` skill, `local-testing.md`), and they are also faster and offline.

Two things follow from the proxy being a live application:

- **It requires a writable environment.** A rendered page's buttons fire the real smart services and write
  real data. There is no per-button allowlist and that is a decision, not a gap.
- **It needs a render session a person opened** in appian-dev's web interface. The environment's password
  is never stored, so nothing here can open one. If the proxy says no session is open, say so and ask
  — do not try a different environment.

A page listed with an error instead of a url cannot be addressed, and the error says why. Read it
rather than retrying.

---

## Diagnosing the surface itself

```
getDevMcpVersionInfo()
```

Reports the plugin's version (from its `/meta`), this MCP server's own build stamp, **the active tool
profile**, and recommended actions.

Reach for it when a tool misbehaves, when a fix is expected but not taking effect, or when a tool you
expected is missing — the profile is what decides which surface you are talking to, and a missing tool
is much more often a profile than a bug. It also distinguishes "this is broken" from "you are talking
to stale code", which is worth knowing before you report anything.
