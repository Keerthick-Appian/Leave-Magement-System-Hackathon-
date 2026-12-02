# Security

## In one screen

Read this, then only the section your step needs (`grep -n '^##' security.md`).

- **Who may edit and view each OBJECT** is in `security.yaml` at the branch root: a default per kind, and
  an entry for each object that differs, with groups by name. A role an entry leaves out holds nobody. A
  new object gets its kind's default. Changing a default needs `merge -with-security-defaults`. Object
  files hold no `security` block.
- **Who may USE the app at runtime** is separate. A site page's `visibilityExpr`, a record action's
  visibility and a process model's initiators gate it, each through `a!isUserMemberOfGroup(loggedInUser(),
  cons!PREFIX_ROLE_GROUP)`. A group name string never matches.
- **Who sees which ROWS** is record-level security on the record type, and **a record type the spec
  restricts must have it**: `securityRules` (`FIELDS` through User or Group fields, `GROUPS`, or
  `RELATED_RECORDS`), or else a `securityExpression`. Without it every viewer of the record type sees every
  row — by its address, by a query, by a grid — whatever the pages show. Page visibility and dashboard
  filters are not security. Give each person record a User field when you design the data model, so a
  `FIELDS` rule can reach them; where people are linked only by email, the expression form does it.
- **Who may CHANGE a record** is the process that writes it: its initiator role, and a gateway that
  re-checks the starter's right (`=rule!X(user: pp!initiator, …)`) before the Write Records node. A form's
  gate is only the UI. Restricted data is not written with `a!writeRecords` from a button.
- **A record type's first view is its summary view.** It stays visible to everyone who can see the RECORD —
  so what keeps a record view from someone is row security. A check inside the view's interface only shapes
  what a permitted user sees (`check` refuses a restriction on the view itself).
- All of it, with verified examples and the persona check: `build-playbook.md` → *Security*.

Groups — the auto-generated pair, when to add role groups, the hierarchy, group constants — are in `security-patterns.md` "Group Hierarchy", which also holds the permission table for each object type. Expression examples write record types by name, `'recordType!Case.fields.assignedTo'`, which is the form a branch file holds; the merge sends the uuid form the server stores (`branch-basics.md`).

## Default Security Propagation

A draft is created with the application's `appUuid` — its file's, or the branch's when the file names none — and when the merge creates it, Appian:

1. Adds the new object to the application
2. Applies the application's default security role map to the object — typically PREFIX Administrators as Administrator and PREFIX Users as Viewer

The merge then writes the role map `security.yaml` gives the object — its kind's default, or an entry of its own (see below) — as the whole of what it holds: a role or group the create applied that the map leaves out is removed. The object's own line in the merge names everything removed. An administrator removed is also in its result's `administratorsRemoved`, which `merge_branch`'s summary names even where its compact answer drops the line, because the object is then administered by whoever `security.yaml` names instead. So an object whose kind has a default needs nothing more from you, and one that should grant *less* than that default takes an entry of its own before its first merge. Where `security.yaml` has neither for it, the object keeps the application's default and that becomes the kind's default (below) — unless only people administer it, when it becomes the object's own entry instead; the merge's result says so.

**`<PREFIX> Administrators` should administer every object.** Before the first merge, check that `defaults.groups` and `defaults.constants`, where the file has them, name it under `administrator`. A branch can carry a default administered by one person — the account that created the application — and then every group and constant you create is administered by that person alone. `lint` reports such a default (`security.defaultAdministeredByPeople`); fixing it is a default change, so merge with `-with-security-defaults`.

### What Propagation Does NOT Do

- It does not set object-specific security parameters (like `initiator` on process models or `visibilityExpr` on site pages)
- It does not configure record-level security on record types
- It does not override security you explicitly set — it provides the baseline

You still need to configure object-specific security where the object type supports it.

## Object-Level Security Patterns

### Process Models

A process model has six roles, not the usual three: administrator, editor, **manager**,
viewer, **initiator** and **deny**. Manager governs running process instances, initiator
decides who may start the process, and deny revokes access outright — on a process model
it overrides every other role, including administrator, and only a system administrator
gets past it.

Set them in **`security.yaml`**, at the branch root, where a branch keeps every object's role map. An
object's own file holds none. It has a default per kind, by folder, and an entry for each object whose
map differs, by file path. A kind the application had none of at checkout has no default yet: the first
object of it you merge is created with the site's own default, and that becomes the kind's default here.
Groups are written by name:

```yaml
defaults:
  process-models:
    roles:
      - roleName: administrator
        groups: [CM Administrators]
      - roleName: initiator
        groups: [CM Users]
objects:
  process-models/CM_Approve_Case.yaml:
    roles:
      - roleName: administrator
        groups: [CM Administrators]
      - roleName: initiator
        groups: [CM Case Managers]
```

- **To change one object**, give it an entry under `objects` with its whole map. A role the entry leaves
  out holds nobody, so copy the default and change what differs. Removing the entry puts the object back
  on its kind's default.
- **To change a kind's default**, edit it under `defaults`. That changes every object of the kind that has
  no entry of its own, so a merge refuses it until you say you mean it: `appian-dev merge
  -with-security-defaults` (`withSecurityDefaults` on `merge_branch`). The refusal names every object it
  would reach — show the developer that list first.
- **A new object** gets its kind's default, unless you give it an entry.
- `roles: []` grants nobody. Name a group under `groups` — a draft group too, by its name; the merge
  creates it first and sends its real uuid. A group of a supporting application or the graph resolves by
  name as well. `groupUuids` is for a group nothing here names; a name nothing holds is refused by
  `check` (`security-group-unknown`) and by the merge, before it writes the object.
- Do **not** put a `security` block in an object file: `check` refuses one that disagrees with
  `security.yaml` (`role-map-in-file`), and so do `fmt` and the merge.
- An entry is keyed by the object's file path, so **when you rename or move an object's file, move its
  entry too**. `check` refuses an entry that names no object (`security-entry-without-object`).
- **Each kind has its own role names**, and `check` refuses any other (`security-role-unknown`) — the merge
  would refuse it for every object the entry reaches:

  | Kind (`security.yaml` folder) | `roleName`s |
  |---|---|
  | `groups` | `administrator` only — there is no viewer or editor; a Restricted group is visible to its members and administrators |
  | `process-models` | `administrator`, `editor`, `manager`, `viewer`, `initiator`, `explicit_non_member` (the deny role) |
  | `record-types` | `administrator`, `editor`, `viewer`, `data_steward`, `prod_data_steward` |
  | `sites`, `portals`, `web-apis`, `tempo-reports`, `translation-sets` | `administrator`, `editor`, `viewer` |
  | `applications`, `constants`, `expression-rules`, `decisions`, `interfaces`, `integrations`, `connected-systems`, `documents`, `data-stores` | `administrator`, `editor`, `viewer`, `deny_administrator`, `deny_editor`, `deny_viewer` |
  | `folders` | a content folder's are the row above; a process-model folder's are a process model's |

`appian-dev diff` and `status` show a role map edit as a change to the object it applies to.

**A merge writes this branch's role map, even over one somebody changed on the site.** Role maps are not
versioned, so only a reading against the environment (`branch_status` against `origin`, `appian-dev diff
-against origin`) sees a site-side change: the object reads `targetModified` with `siteRoleMapChanged:
true`. A merge of it says `siteRoleMapReplaced: true` — the site's change was undone. To keep it, rebase
first (the site's role map comes into `security.yaml`), or copy it into the object's entry yourself.
Where the merge reports the site **did not keep** a name, it is usually the merging account named as an
individual user, which Appian leaves out of a role map that account writes: take it out of the entry.

**Never lock the merging account out.** Unless it is a system administrator, the site refuses a role map that
leaves the merging account no `administrator` role (keep a group it is in there) and a process model's
`explicit_non_member` naming it. `check` reports both as `security-self-lockout`.

The `errorAlertGroupUuid` parameter required at creation time is *not* a security setting:
it names the group notified when a process instance errors. It grants no permissions.

Choose the initiator group based on who should be able to start the process:
- General processes (e.g., submit a case): use PREFIX Users
- Role-restricted processes (e.g., approve a case): use the specific role group
- Admin-only processes (e.g., bulk data operations): use PREFIX Administrators

### Sites and Page Visibility

Sites control access at the page level using `visibilityExpr` — a SAIL expression that evaluates to Boolean for each user. Pages without a visibility expression are visible to all users who can access the site. Examples are under "Role-Based Access Patterns" below.

Use visibility expressions when:
- A site has pages for different roles (e.g., admin dashboard vs. user dashboard)
- Certain pages should only appear for managers or supervisors
- You need to hide configuration or reporting pages from end users

### Folders and Documents

Folders get the application's default role map when created, and their kind's default from `security.yaml`; the auto-generated folders and their roles are listed in `security-patterns.md` "Folders". Adjust folder security only when you need to restrict developer access to specific folders.

Documents inherit security from their parent folder. Upload documents to the appropriate folder and the folder's security applies automatically. No additional document-level security configuration is typically needed.

### Expression Rules, Interfaces, Constants

These objects rely entirely on their role map — the application's default at create, and the kind's default in `security.yaml`. They don't have object-specific security parameters. The role map determines who can view, edit, and administer each object in Designer. It does not gate runtime use: any user can run an expression rule or interface, or read a constant, used by a page, record view, process or interface they can access. Control end-user access at the site, page, record type, process model and record-level security instead.

### Record Types

Record types have two layers of security:
1. **Object-level security** — who can see the record type definition (its role map, in `security.yaml`)
2. **Record-level security** — who can see which individual records (configured separately, see below)

## Record-Level Security

By default, any user with Viewer permission to a record type can see all records. Record-level security adds row-level filtering so different users see different subsets of data.

### When to Configure Record-Level Security

Configure it when:
- Different roles should see different records (e.g., agents see only their assigned cases)
- Sensitive data should be restricted to specific groups
- Users should only see records related to their department, region, or team

Skip it when all users with access to the record type should see all records.

### Security Expressions

Use `a!queryFilter()` or `a!queryLogicalExpression()` to define filter conditions. These filters are automatically applied everywhere the record type is queried — grids, reports, record lists, related records.

```
/* Owner-based: users see only records assigned to them */
a!queryFilter(
  field: 'recordType!Case.fields.assignedTo',
  operator: "=",
  value: loggedInUser()
)

/* Users see records assigned to them OR records they manage */
a!queryLogicalExpression(
  operator: "OR",
  filters: {
    a!queryFilter(
      field: 'recordType!Case.fields.assignedTo',
      operator: "=",
      value: loggedInUser()
    ),
    a!queryFilter(
      field: 'recordType!Case.relationships.employee.fields.manager',
      operator: "=",
      value: loggedInUser()
    )
  }
)

/* Status-based: hide archived records */
a!queryFilter(
  field: 'recordType!Case.fields.statusId',
  operator: "<>",
  value: cons!CM_STATUS_ARCHIVED_ID
)
```

**A security expression that calls a rule naming the record type** (its fields, for the filters) is a
cycle for the record type's first merge: neither object can be created before the other. The merge
names it and stops. Merge the record type once with `securityExpression: ""` while it holds no rows,
then restore the expression and merge again straight away — until the second merge, every viewer sees
every row. Keep the filters in the expression itself and the cycle does not arise.

### Security Rules vs. Security Expressions

Appian offers two approaches to record-level security:
- **Security rules** — a guided, no-code configuration experience. Preferred for most use cases. Supports inheritance from related record types.
- **Security expressions** — expression-based filter conditions for complex logic. Cannot be combined with security rules on the same record type.

Use security rules when possible. Use security expressions when the logic requires complex joins or conditions that the guided experience doesn't support.

### Writing a Security Rule in the File

A security rule is authorable YAML, not a designer-only setting. The same shape appears in three
places in a record type's file, and **which memberships each accepts differs**:

| Where | What it controls | `membershipType` |
|---|---|---|
| `securityRules:` (a list) | which rows a user sees | `GROUPS`, `FIELDS`, `RELATED_RECORDS` |
| `views[].securityRule` | who can open that view | `COMBINED`, `MEMBERSHIP_ALL` |
| `actions[].securityRule` | who can start that action | `COMBINED`, `MEMBERSHIP_ALL` |

`COMBINED` admits the union of `groupUuids` and `fieldUuids`, so **restricting a view to groups is
`COMBINED` with `groupUuids`, not `GROUPS`** — `GROUPS` is refused there. `MEMBERSHIP_ALL` admits
everyone and restricts only through `conditions`.

Every identifier inside a rule is a uuid the server minted — the fields it admits users from, the
relationships it reaches through, the field each condition compares. So write the **names** and let
the merge resolve them:

```yaml
securityRules:
  - membershipType: FIELDS
    fields: [owner, backupOwner]        # → fieldUuids, in this order
    conditionOperator: AND
    conditions:
      - fieldName: status               # → field
        operator: '='
        value: Open
        valueType: LITERAL
      - fieldName: customer.region      # a related record type's field, two keys out of one name
        operator: not null
```

`fields:` and `fieldName:` may dot through relationships (`customer.region.directorId` is two hops,
and it walks as far as you write); each resolves to the field's uuid *and* the relationship path to
reach it. How deep Appian itself allows a rule to reach is the server's call, not this mechanism's —
a path it rejects comes back as a merge error.
`relationship: customer` is the `RELATED_RECORDS` form. Operators are spelled exactly `=`, `<>`,
`>`, `>=`, `<`, `<=`, `in`, `not in`, `is null`, `not null`; `in`/`not in` require `valueType:
CONSTANT` and a constant's uuid as the `value` (`appian-dev uuid <constant name>`); `is null`/`not null` take no `value`. Full rules for
the naming: `references/branch-basics.md`.

A **new** record type with row-level security is one merge — the create writes the rules on a second
pass of its own. A rule that reaches through a relationship declared in the *same* edit needs one
further merge, and the merge result says so.

Two traps when editing a **checked out** record type:

- `securityRules` **replaces every rule**. Deleting one item deletes that rule on the server; to
  change something else on the record type without touching the rules, omit the whole key.
- A rule read back with `unsupportedFilter: true` or `unsupportedMembership: true` holds something
  this API cannot represent, and any write carrying it is refused with a 400. Do not "fix" it by
  deleting it — that deletes a real rule. Omit the whole `securityRules` field and tell the
  developer it has to be edited in the record type designer.

### Design the data model so a rule can reach the people

A `FIELDS` rule admits users from a **User or Group field**, on the record or reached through its
relationships. A person record whose account is only a Text email cannot be reached by one, so "an
assessor sees the assessments they own" is then not expressible as a rule, and the app ends up with no
record-level security at all: both grading runs on 2026-10-19 lost marks for exactly that. Give each
person record a User field holding their account, relate the other records to the person, and the
rule is `fields: [assessor.account]`. Do this when you design the record types, not after.

Where a rule cannot say it, write `securityExpression:` on the record type instead: an expression
returning `a!queryFilter`s or `a!queryLogicalExpression`, as in the examples above. A record type
takes one or the other, never both.

**Prefer `securityRules` where they can say it** — they are data the designer shows, where an
expression is code to read. Both are enforced locally as on the site: a `securityExpression` is
evaluated as the querying user and ANDed into every query of the record type — grids, views, pickers
and aggregations — so run as each persona to see what each is shown. Never remove the security to
test and then merge without it: that ships the application with no record security. To remove an
expression on purpose, write `securityExpression: ""`; deleting the line leaves the site's
expression in place, and `check` refuses the deletion.

**A security expression must not return a filter that can be null.** An `a!queryFilter` with an
`applyWhen` is null for every user the `applyWhen` is false for, and returned bare or in a list, a null
filter fails every query of the record type for those users (`tvJavaBridge is null`), process gateways
included; so does the save of a gateway that queries the type, when you are one of those users. To
exempt a group, wrap the filter in `a!queryLogicalExpression(operator: "AND", filters: {…})`, which drops
a null filter, or put the condition in the filter's `value`. `check` refuses the bare shape.

**A security expression must not come back to its own record type.** Filtering through a relationship
whose target is the same record type (`'recordType!X.relationships.directReports.fields.email'` on
`X`), or querying `X` inside `X`'s security expression, applies the expression to itself without end:
the site overflows its stack on every query by a user the expression does not admit outright, and can
need a restart. `check` and the merge refuse both. For a manager-sees-their-reports rule, filter on a
column of the row itself (`managerEmail`), or through a relationship to another record type such as a
hierarchy table whose own security does not lead back. Work a security expression out locally with
`test -row` and `-user`; never by merging experiments to a shared site.

### Common Record-Level Security Patterns

- **Owner-based**: users see only records where they are the owner/assignee (`field = loggedInUser()`)
- **Group-based**: members of a group see all records, others see only their own (combine group check with owner filter using OR)
- **Status-based**: restrict visibility based on record status (e.g., draft records visible only to creator)
- **Hierarchy-based**: managers see their direct reports' records (use relationship fields)

## Role-Based Access Patterns

Map business roles to Appian groups, then use those groups consistently across all security touchpoints. Reference each group through its Group constant — a group name string never matches (see `security-patterns.md` "Group Constants").

### Security Expression Functions

Use these in page visibility, record action visibility and interface conditional logic. `a!isUserMemberOfGroup` already returns a Boolean, so don't wrap it in `if(..., true, false)`.

```
/* Role check — e.g. an admin-only site page's visibilityExpr */
a!isUserMemberOfGroup(loggedInUser(), cons!CM_ADMIN_GROUP)

/* Any of several roles */
or(
  a!isUserMemberOfGroup(loggedInUser(), cons!CM_ADMIN_GROUP),
  a!isUserMemberOfGroup(loggedInUser(), cons!CM_SUPERVISOR_GROUP)
)

/* Role + data condition — e.g. a record action's visibilityExpr: case managers can edit open or in-progress cases */
and(
  a!isUserMemberOfGroup(loggedInUser(), cons!CM_CASE_MANAGER_GROUP),
  contains(
    {cons!CM_STATUS_OPEN_ID, cons!CM_STATUS_IN_PROGRESS_ID},
    rv!record['recordType!Case.fields.statusId']
  )
)
```

For all authenticated users, omit `visibilityExpr` entirely.

### Interface Conditional Visibility

```
a!sectionLayout(
  label: "Admin Controls",
  showWhen: a!isUserMemberOfGroup(loggedInUser(), cons!CM_ADMIN_GROUP),
  contents: {
    a!buttonArrayLayout(
      buttons: a!buttonWidget(
        label: "Edit",
        style: "OUTLINE",
        showWhen: local!record['recordType!Case.fields.statusId'] = cons!CM_STATUS_OPEN_ID
      )
    )
  }
)
```

### Where Role Checks Apply

- **Site page visibility** — `visibilityExpr` on site pages
- **Interface conditional visibility** — `showWhen` on components and sections
- **Record action security** — expressions controlling who can execute record actions
- **Process model security** — the `initiator` role for process initiation
- **XOR gateway conditions** — routing process flow based on the initiator's role

## Least-Privilege Principles

- Start with the auto-generated Administrators and Users groups — don't over-engineer the group hierarchy upfront
- Grant Viewer permissions by default; escalate to Editor or Administrator only when needed
- Use the Deny permission level sparingly — it overrides all other permissions for that group, which can cause confusing behavior
- Restrict process model initiation to the narrowest appropriate group
- Configure record-level security to show users only the data they need
- Use site page visibility to hide admin-only pages from regular users
- When in doubt, restrict access and widen it later — it's easier to grant access than to revoke it

## Pitfalls

- Writing an object's `security.yaml` entry with only the role you are changing — a role the entry leaves out holds nobody, so copy the default and change what differs
- Using user-specific security instead of group-based security — Appian recommends always using groups in role maps, never individual users
- Assigning a role to a group that doesn't exist — the write will fail
- Confusing application security with object security — the application's role map controls who can manage the application itself, not the objects inside it. Each object has its own role map.
- Forgetting that users in multiple groups get the highest permission — if a user is in both a Viewer group and an Administrator group, they get Administrator access. Deny is the exception, and it does not work the same way everywhere: on a process model a denied group wins no matter what else the user holds, while on a content object a permission granted to the user *individually* outranks a deny on one of their groups at that same level. Don't rely on the difference — assume a deny takes effect
