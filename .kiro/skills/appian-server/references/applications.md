# Applications

**Why this is here:** an application is not an object a checkout carries. A branch directory is a checkout
*of* an application, so the application has to exist before there is anything to check out — and its
object *membership* is not a kind any checkout carries, so no file records it and no merge fixes it.

Naming conventions, prefix collisions, the role-group hierarchy and the object-creation workflow are
in the **`appian`** skill's `applications.md`. Those are decisions the files carry. This file is the
five calls.

## Table of Contents

- [Creating one](#creating-one)
- [What creation produces, and reading it back](#what-creation-produces-and-reading-it-back)
- [Finding an existing one](#finding-an-existing-one)
- [Membership](#membership)
- [Deletion: there is no tool, and what to say instead](#deletion-there-is-no-tool-and-what-to-say-instead)

---

## Creating one

```json
{
  "name": "Case Management",
  "prefix": "CM",
  "description": "Optional description"
}
```

- `name` (required) — the display name
- `prefix` (optional) — the naming prefix for every object in it, e.g. `CM`. Auto-generated from the
  name if omitted, and an auto-generated prefix is rarely the one you want; choose it.
- `description` (optional)

`createApplication` returns the application uuid. **Keep it** — `checkout_branch` needs it, and so
does every object creation that should land in the application.

`listApplications` **before** creating is the collision check, because applications are global and not
scoped to anything. It covers two collisions: the name (exact, case-insensitive, or close enough to
confuse) and the **prefix** (exact, case-insensitive, or overlapping — `CM` against `CMS`). The prefix
is the worse of the two: two applications sharing one make every constant and rule name ambiguous.
When either turns up, say what exists, say what it would cost, and suggest a specific alternative
rather than asking an open question. Then let the developer choose.

`updateApplication` changes the metadata. The prefix does not propagate retroactively — objects
already named keep their names — so renaming a prefix after objects exist buys inconsistency, not a
rename.

---

## What creation produces, and reading it back

Creating an application auto-generates, from its prefix:

- **PREFIX Administrators** group
- **PREFIX Users** group (Administrators are members)
- A default rule folder, a document folder (Knowledge Center), and a process model folder

Call **`getApplication(uuid)` straight after `createApplication`** — without asking — and keep
`defaultObjects`:

```
administratorsGroupUuid, usersGroupUuid, rulesAndConstantsFolderUuid,
knowledgeCenterUuid, artifactsFolderUuid, artifactsFolderConstantUuid,
documentationFolderUuid, processModelFolderUuid
```

Security configuration and folder placement all need them, and finding them later means searching for
objects you already had in hand. Report what was created, with the uuids.

They are real objects and they check out, so once a branch exists they are files like any other — the
uuids are a shortcut, not the only way to have them.

---

## Finding an existing one

`listApplications` is also the bootstrap: before any branch exists, nothing local can tell you which
application uuid to connect a branch to. That is the one situation where this is the *first* call of
a task rather than an aside.

`getApplication(uuid)` for one application's metadata and its `defaultObjects`.

---

## Membership

```
listApplicationObjects(appUuid)
addObjectsToApplication(appUuid, …)
```

**Why these are here:** membership is an application-level fact, and a checked out branch holds only
the kinds a checkout carries. So counting the branch's files is not the same question — an application can
contain an AI skill or a robotic task the branch has no file for, and an object can exist on the
server without belonging to any application.

Objects created through `appian-dev new` or `new_object` carry the branch's `appUuid`, so they land in
the application on merge. `addObjectsToApplication` is what fixes an object created some other way, or
one that was created before the application existed.

`listApplicationObjects` returns counts and lists by type. Use it when the question really is
membership; for "what is in this application", the branch's `.devmcp/overview.yaml` is a better
answer and free.

---

## Deletion: there is no tool, and what to say instead

Deleting an application is the most destructive operation available and **there is deliberately no
tool for it in either skill**. Say so, and direct the developer to Appian Designer.

Do not substitute deleting the application's objects one by one. That is a different and larger
action, and it needs its own confirmation per object.

What to tell them so they can decide — and note that most of the surprise here runs the *other* way:

**Deleting an application removes the container only.** The design objects survive.

| Deleted | Preserved, but unassociated |
|---|---|
| Application metadata (name, description, prefix, urlIdentifier) | Every record type, interface, expression rule, process model, constant, site |
| The container definition | The auto-generated groups and folders |

After deletion the objects remain functional but lose their application context: prefix conventions
are no longer enforced, the auto-generated groups and folders may be orphaned, and the application
cannot immediately be recreated under the same name.

**List what it contains first** — `listApplicationObjects(uuid)` — and report it as counts, so the
developer is deciding about a specific thing:

```
Application "<Name>" (<uuid>) — deleting it in Appian Designer would:

Permanently remove:
- The application container (metadata only)

PRESERVE, but leave unassociated:
- <N> record types, <N> interfaces, <N> expression rules,
  <N> process models, <N> constants, <N> sites
- Auto-generated groups: <names>
- Auto-generated folders: <names>

Impact: those objects keep working but lose application context; the
auto-generated groups and folders may be orphaned; the name cannot be
reused immediately.

If you want the objects gone too, they have to be deleted individually
first — say so and I will take them one at a time.

This cannot be undone, and I cannot perform it: delete the application
in Appian Designer.
```

If what they actually wanted was the objects gone, that is thirteen-plus deletes through the files
(`appian` skill, "Deletions and Other One-Way Changes"), each of which the merge refuses first — and a
record type's database table survives every one of them, with its rows.
