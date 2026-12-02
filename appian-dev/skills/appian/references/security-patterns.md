# Security Patterns Reference

## Table of Contents

- [Group Hierarchy](#group-hierarchy)
- [Per-Object-Type Permission Levels](#per-object-type-permission-levels)
- [Managing Groups](#managing-groups)

Security design — default security propagation, process model roles, record-level security, and the security expression patterns (role checks, page visibility, record action visibility) — is in `security.md`. This file holds the group hierarchy, the permission tables, and group operations.

## Group Hierarchy

Groups map business roles to platform permissions. They are referenced by process models, sites, folders and security expressions throughout the application, so create them early — right after the application (see `change-planning.md` "Dependency Ordering").

### Auto-Generated Groups (created with the application)

| Group | Naming Pattern | Members | Purpose |
|---|---|---|---|
| PREFIX Users | `{prefix} Users` | PREFIX Administrators + creator | All end users of the application |
| PREFIX Administrators | `{prefix} Administrators` | Creator | Developers and admins who manage design objects |

Properties for both auto-generated groups:
- Group Type: Custom
- Visibility: Restricted
- Membership: Closed
- Privacy Policy: Low
- Parent: None

These two are the application's default security groups: every object created in the application gets PREFIX Administrators as Administrator and PREFIX Users as Viewer, and then the merge replaces that with whatever `security.yaml` gives the object (see `security.md` "Default Security Propagation"). `appian-dev uuid "PREFIX Users"` prints a group's uuid; in `security.yaml` you name them.

### When to Create Additional Groups

Do not create groups speculatively. Start with the auto-generated pair and add a role group only when a concrete security requirement demands it:
- Different users need different record-level access (e.g., managers see all cases, agents see only assigned cases)
- Site pages should be visible only to certain roles
- Process model actions are restricted to specific roles
- Record actions (create, update, delete) are role-gated

### Extended Hierarchy for Role-Based Applications

```
PREFIX Users (auto-generated)
├── PREFIX Administrators (auto-generated, member of Users)
├── PREFIX Managers (custom, member of Users)
├── PREFIX Case Workers (custom, member of Users)
└── PREFIX Reviewers (custom, member of Users)
```

- Create each role group as a file in `groups/` (shape: `supporting-objects.md` "A Group's File"): `name` in the form `PREFIX RoleName`, Title Case (`CM Case Managers`, `CM Supervisors`), optional `description`, and `parentGroupUuid` set to the PREFIX Users group's uuid. `parentGroupUuid` makes the new group a member of that parent, so its users inherit the base access granted to PREFIX Users. It is create-time only (see "Groups" below).
- Keep the hierarchy shallow — one level of role groups under PREFIX Users.
- After creating the groups, create a GROUP constant for each group a security expression will reference.

### Group Constants

| Constant Name | Type | Value | Purpose |
|---|---|---|---|
| `PREFIX_ADMIN_GROUP` | GROUP | PREFIX Administrators group | Admin role checks |
| `PREFIX_ALL_USERS_GROUP` | GROUP | PREFIX Users group | Base user role checks |
| `PREFIX_MANAGER_GROUP` | GROUP | PREFIX Managers group | Manager role checks |
| `PREFIX_CASE_WORKER_GROUP` | GROUP | PREFIX Case Workers group | Case worker role checks |

Name them `PREFIX_ROLE_GROUP`, singular (`CM_SUPERVISOR_GROUP`, not `CM_SUPERVISORS_GROUP`). A GROUP constant's `value` is the group's name; the constant stores the group itself (`supporting-objects.md` "Constants").

Always reference groups through Group constants, never a name or ID typed into an expression. A Group constant holds the group's ID, so it survives renames and lets the reference be changed in one place. A name string does not work at all where a Group is expected: `a!isUserMemberOfGroup(loggedInUser(), "CM Supervisors")` casts the text to Group, which does not resolve (`togroup("CM Supervisors")` is null), so the check returns `false` for everyone with no error.

```
/* ❌ WRONG - a name string never matches; always false, no error */
a!isUserMemberOfGroup(loggedInUser(), "CM Supervisors")

/* ✅ CORRECT - Group constant holds the group's ID and survives renames */
a!isUserMemberOfGroup(loggedInUser(), cons!CM_SUPERVISOR_GROUP)
```

## Per-Object-Type Permission Levels

### Applications

| Permission Level | Can Do |
|---|---|
| Administrator | Full control: update security, delete app, import/export, manage contents |
| Editor | Update properties/contents, import, delete app, view security |
| Viewer | View properties/contents, export, create/manage own packages |
| Deny | No access |

Application security controls who can manage the application itself. It does not control access to objects inside the application — each object has its own role map.

### Process Models

| Permission Level | Can Do |
|---|---|
| Administrator | Full control over the process model definition |
| Manager | Manage running process instances |
| Editor | Edit the process model |
| Initiator | Start new process instances |
| Viewer | View the process model and running instances |
| Deny | No access |

All six roles are readable and writable; who may start the process is the `initiator` role. Choosing the initiator group and the write-replaces-everything rule: `security.md` "Process Models".

### Sites

| Configuration | How It Works |
|---|---|
| No `visibilityExpr` | Page visible to all users who can access the site |
| `visibilityExpr` set | Page visible only when expression evaluates to `true` for the user |

Site-level security comes from the application role map; page-level security is the page's `visibilityExpr` (examples: `security.md` "Role-Based Access Patterns").

### Folders

Auto-generated folders receive this security:

| Role | Permission |
|---|---|
| Default (All Other Users) | No Access |
| PREFIX Administrators | Administrator |
| PREFIX Users | Viewer |

Auto-generated folders:
- PREFIX Process Models (process model folder)
- PREFIX Rules & Constants (rule folder)
- PREFIX Knowledge Center (document knowledge center)
- PREFIX Artifacts (document folder, child of Knowledge Center)
- PREFIX Application Documentation (document folder, child of Knowledge Center)

Additional folders get the application's default role map when created, and their kind's default from `security.yaml`. Documents inherit their parent folder's security.

### Record Types

1. **Object-level** (its role map, in `security.yaml`):

| Permission Level | Can Do |
|---|---|
| Administrator | Full control over record type definition |
| Editor | Edit record type configuration |
| Viewer | View records and use in queries |
| Deny | No access |

2. **Record-level** (row-level filtering): configured separately on the record type, controls which individual records each user can see, and applies automatically to all queries against the record type — see `security.md` "Record-Level Security".

### Expression Rules, Interfaces, Constants

These objects use only their role map — the application's default at create, and their kind's default in `security.yaml` — and have no object-specific security parameters. The role map governs design-time access in Designer, not runtime use (see `security.md` "Expression Rules, Interfaces, Constants"):

| Permission Level | Can Do |
|---|---|
| Administrator | Full control (edit, delete, manage security) |
| Editor | Edit the object (also needed to update a constant's value from a process model) |
| Viewer | View the object in Designer |
| Deny | No access |

### Groups

A group's role map has **one role, administrator**: whoever holds it manages the group's membership and
properties, and can see the group and read its members. `viewer` and `editor` are refused ("Invalid role
'viewer' for group. Valid roles: administrator").

**Every group this branch creates is Restricted**, as the merge creates it: only its **members and
administrators** can see it. For anyone else `group()` is "Insufficient permission", `a!groupsByName` and
`a!groupMembers` answer nothing, and `getdistinctusers` raises `[InvalidGroupException]`.
`a!doesGroupExist`, and `a!isUserMemberOfGroup(loggedInUser(), …)` about the caller themselves, are not
affected. Local runs answer the same way. So a rule that reads a group's members on behalf of somebody
outside it — a notification recipient lookup, a picker of a team's users — fails for them, on the site as
locally. One way forward is to make the group whose users run it an **administrator** of the group being
read — but administration also lets every one of them add and remove that group's members, including
themselves, so it is a grant of the group's privilege, not of a read:

- **Per group, in an `objects` entry for that group's file — never under `defaults.groups`.** A default
  makes the reader group administrator of every group in the application, its own admin group included.
- **Only the reader group, and only on the group it reads.**
- **Never from a less privileged role to a more privileged one.** Managers administering HR
  Administrators can make themselves HR administrators. If a less privileged role needs a more
  privileged group's members, do not grant it: keep the list it needs somewhere it may read (a record
  type with row security, or a group of its own), and say in your summary what was decided and why.
- `defaults.groups` stays the application's admin group alone, as `build-playbook.md` writes it.

Say what you granted, and to whom, to the person before merging. A group's visibility itself (Public)
can be changed only in the Appian designer.

A group is addressed by **uuid**, like everything else — the file is named `groups/<Name>.yaml`, but the group is read and written at `/groups/{uuid}`, which `appian-dev uuid groups/<Name>.yaml` prints — the file holds none. Its role map, and its grants on other objects, are written by name in `security.yaml` (`groups: [CM Case Managers]`). The file name is a convenience, not an address: renaming a group does not move it, and a name in place of a uuid answers 403, which reads misleadingly as a permissions problem.

Hierarchy is settable only at creation. Add `parentGroupUuid` — the parent's **uuid**; there is no name form for this key: a merged group's uuid is printed by `appian-dev uuid`, and a draft group's is its `local-…` id, which `appian-dev uuid` prints too — to a new group's draft file before its first merge. It is not returned when the group is read back, so it disappears from the file after merging — that absence is the API's, not a lost value, and re-adding it later to an existing group's file does nothing (a group merge accepts `name` and `description` and nothing else).


---

## Managing Groups

Everything below addresses a group by **uuid**, printed by `appian-dev uuid`; its file holds none. A group name is not an
address — and it is ambiguous besides, since "Administrators" exists in more than one application.

### Deleting a Group

A group delete reaches the server and cannot be undone, so it is confirmed — and a group needs more
care than other kinds for two reasons.

**First, make sure you have the right group.** The file settles it: grep `groups/` for the name;
the file you find is the group you will act on, and `appian-dev uuid <that file>` its uuid. If more than one file matches, ask
which. Removing that file is the delete.

**Second, a group looks unreferenced when it is not.** A group uuid is `_e-`-shaped and the local
reference scanner recognizes no such id, so the branch graph shows **no inbound edges for any
group, ever**. An empty grep is not an answer here. What to check:

- **`getObjectDependents(uuid)`** (DevMCP, `appian-server` skill) — the only real answer for
  references the graph would have found. Call it where it is available.
- **`constants/`** — grep for the group's name and its uuid. `PREFIX_ADMIN_GROUP`-style GROUP
  constants hold the group by name and will be left holding an invalid one. A hit is definite; a
  miss is not.
- **Child groups and direct members** — the branch's data store, not the group's file. `members`
  in `groups/<Name>.yaml` is always null; membership is runtime data, and it lives in
  `data/<scenario>/data.sqlite` once `checkout_branch runtimeData=true` has filled it:

  ```sql
  -- children: a parent relationship IS membership
  select c.groupName from group_member_group m
    join appian_group p on p.id = m.group_id
    join appian_group c on c.id = m.member_id
   where p.groupName = 'PREFIX Users';
  -- direct members
  select username from group_member_user m
    join appian_group g on g.id = m.group_id
   where g.groupName = 'PREFIX Users';
  ```

  Join on `groupName`, never on an id you got from the server: the store's group ids are **minted
  locally** and do not match the site's. Members lose whatever this group granted them.
- **Security expressions** — grep for the name and the uuid, then still say the search was
  incomplete: a record-level security expression or a process node condition can reach the group
  through a constant, which no name grep sees.

A group delete never deletes its child groups. What to tell the developer: the children by name and
that they will be orphaned — hierarchy
flattens, inherited permissions stop, and each child then needs permissions granted directly — the
member count, the constants that will hold a dead name, and that security expressions may break in
places the search could not see.

Ask for a typed `DELETE <GroupName>` when the group has child groups or anything referencing it (a
GROUP constant, an expression); otherwise a yes/no is enough (`confirmation-patterns.md` → Deletes).
When there are children, offer the alternatives as well:

- **Top-down** — delete the children first, then the parent. Clean removal of the branch.
- **Reparent, then delete** — one edit per child in the branch's directory: `appian-dev users
  -remove-from "<Old Parent>" "<Child>"` and `-add-to "<New Parent>" "<Child>"`, then `push_data` with
  `memberships=true`. The
  push is a mirror, so moving the row is both the removal and the addition — and because the old
  parent loses a member, the push refuses until `expectRemoves` states its count. Neither the group's
  file nor `parentGroupUuid` can do this: a group file carries no parent pointer, and a merge
  accepts only `name` and `description`.
- **Parent only** — the children survive as top-level groups, and someone has to grant them
  permissions by hand.

### Renaming a Group

Safe, and cheaper than it looks: a group is uuid-based internally, so its uuid never changes,
memberships and hierarchy survive, and **GROUP constants follow the rename automatically**.

What does not follow is **text that compares or displays the old name** —
`group(cons!PREFIX_MANAGER_GROUP, "groupName") = "OldName"`, a name in a label or message, a name in
a process model condition or assignment. Grep the whole branch for `"OldName"` before you merge, fix
what you find in the same pass, and say plainly if anything is left over. A name passed to
`a!isUserMemberOfGroup` never worked (see "Group Constants") — replace it with a Group constant.

One local consequence worth knowing: the *file* keeps its old path, so `groups/OldName.yaml` now
holds a group named `NewName`. That is not a failed rename — the group is addressed by uuid and the
file name was never its identity.

### Adding and Removing Members

Membership is not a tool call. Edit the branch's data store — a row in `group_member_user` per
user, in `group_member_group` per child group — and `push_data memberships=true` makes the server
hold it. There is no "add" and no "remove" verb: the file is the state. A member the store has is
added; **a member on the server that the store does not have is removed only if this branch read it
from the site and has since taken it out** — one added on the site since, and every member of a group
whose members the branch never read (`checkout -sync-users` or `-runtime-data` reads them), is left
in place and counted. It refuses until `expectRemoves` names each group's exact removal count, which
a `dryRun=true` push reports first.

Adding twelve users and dropping three is one push, not fifteen calls.

A push affects **direct members only**, which is what the store holds. A user who is a member
through a child group keeps that access, so query `group_member_user` for the username first: if it
is not there, the membership is indirect and removing it means changing the hierarchy instead.

Removing a member needs no ceremony, with one exception worth a question first: the **last member of
an administrator group**, which leaves nobody able to administer it.

One row in that store has a second use, and it is worth keeping the two apart. A membership added so
that a group-gated view, action or site page can be **tested locally** goes in the same table, and
`local-testing.md` → "Making a group gate answer true without a server" is how (including for a group
nobody has merged, which gets a local id and can therefore be tested before it exists on any site).
Because the push is a mirror, a membership invented for a test is one the server is told to add —
so decide which kind of row you are writing before you push.
