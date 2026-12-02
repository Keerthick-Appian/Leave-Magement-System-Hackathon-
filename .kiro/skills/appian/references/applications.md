# Applications

An application is the one thing in this workflow that is **not** a file. A branch directory is a
checkout *of* an application, so the application has to exist before there is anything to check out,
and `appian-dev new` says so rather than pretending otherwise. Creating one, and reading back the
groups and folders it generated, is in the **`appian-server`** skill (`references/applications.md`
there).

What is here is what you need in order to *name* things and to *sequence* the work — decisions the
files carry and the server has no opinion about.

## What Creation Produces

Creating an application auto-generates, from its prefix:

- **PREFIX Administrators** and **PREFIX Users** groups (see `security-patterns.md` "Group Hierarchy")
- A default rule folder, a document folder (Knowledge Center), and a process model folder

They are real objects and they check out, so after `checkout_branch` they are files like any other.
Their uuids also come back from the create call, which is the cheaper way to have them in hand.

## Application Prefix Convention

The prefix propagates to every object in the application:

- Record types: `CM Case`, `CM Customer` (prefix + Title Case singular; the plural name has no prefix)
- Tables: `CM_CASE`, `CM_CASE_STATUS`
- Interfaces: `CM_Dashboard`, `CM_CaseForm`
- Expression rules: `CM_GetFullName`, `CM_IsEligible`
- Process models: `CM Create Case`, `CM Reassign Case`
- Constants: `CM_ADMIN_GROUP`, `CM_STATUS_OPEN_ID`
- Groups: `CM Administrators`, `CM Case Managers`
- Sites: `CM Case Management` (object name), `Case Management` (display name)

**A prefix collision is worse than a name collision.** Two applications sharing `CM` make every
constant and rule name ambiguous — whose is `CM_ADMIN_GROUP`? Applications are global, not scoped
to anything, so the check is a list of what already exists before the name is chosen. When one turns
up, say what exists, say what the collision would cost, and suggest a specific alternative rather
than asking an open question: "Case Management" already holds `CM`, so "Customer Management" wants
`CUST`. Then let the developer choose.

---

## Role Groups

Add role groups only where a security requirement needs them (different record-level access,
role-restricted pages or actions); many applications need only the auto-generated pair. The
hierarchy, the GROUP constants and when to add a group are in `security-patterns.md` "Group
Hierarchy"; the group's file is in `supporting-objects.md`. The one thing to get right in the
branch: set `parentGroupUuid` — the uuid of `PREFIX Users`, which `appian-dev uuid "PREFIX Users"` prints — on each role group's draft **before its
first merge**. It is create-only and never returned, so a group merged without it cannot be given a
parent by editing its file, and `appian-dev check` cannot see that it is missing. Verify the
hierarchy in the branch's data store (`group_member_group`, `security-patterns.md` "Managing
Groups").

---

## Complete Application Creation Workflow

For a multi-role application, in order. Steps 1 and 2 are the only ones that are not file work.

1. **Create the application** — `appian-server` skill. Keep the application uuid and the
   `defaultObjects` uuids it reports.
2. **Check it out as a branch** — `checkout_branch` with that uuid. Everything after this is files.
3. **Role groups, only where a security requirement needs them** — `appian-dev new group <name>…`,
   then add `parentGroupUuid: <PREFIX Users uuid>` to each draft before its first merge. After the merge, `appian-dev uuid <group name>` prints each group's uuid; the file holds none.
4. **Group constants** — `appian-dev new constant <name>…`, `type: GROUP`, `value` the group's
   name, for each group a security expression references.
5. **Data model** (`record-types.md`, `relationship-patterns.md`) — reference tables (Status,
   Priority) first, then entity tables, then relationships **on both sides**. Don't add sample data
   unless asked — tell the developer none was added.
6. **Interfaces, process models, sites** — the per-kind reference for each, using the group
   constants in security expressions.
7. **Check, run, merge** — `appian-dev check`, drive the pages with `sail`, then `merge_branch`.
   The merge dispatches each draft after the drafts it references (SKILL.md "Merge Order").

Steps 3–6 all produce files, so they can be written and checked in any order and merged together.
The ordering that matters is the merge's, not the authoring's.
