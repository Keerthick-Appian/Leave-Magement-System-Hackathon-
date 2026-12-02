# Record Types

## Table of Contents

- [The Object File](#the-object-file)
- [Source Configuration](#source-configuration)
- [Field Configuration](#field-configuration)
- [Naming Conventions](#naming-conventions)
- [Standard Field Structure](#standard-field-structure)
- [Relationships](#relationships)
- [Updating Record Types](#updating-record-types)
- [Record Views](#record-views)
- [Record Actions](#record-actions)
- [User Filters](#user-filters)
- [Common Pitfalls](#common-pitfalls)
- [Deletes, Collisions, and What to Complete Without Asking](#deletes-collisions-and-what-to-complete-without-asking)
- [Title Expression](#title-expression)
- [Adding Several Relationships at Once](#adding-several-relationships-at-once)
- [Sample Data](#sample-data)
- [Custom (Calculated) Record Fields](#custom-calculated-record-fields)

Expressions in this file (`visibilityExpr`, a title expression, a custom field) are written by name —
`'recordType!Case.fields.statusId'` — which is how a branch file holds them; the merge adds the uuids.

## The Object File

`record-types/CM_Case.yaml`. `new_object` writes the source configuration and a single `id` primary key; you add the rest of the fields:

```yaml
createTable: true
description: Support cases submitted by customers
fields:
  - fieldName: id
    fieldType: INTEGER
    isPrimaryKey: true
  - fieldName: title
    fieldType: TEXT
  - fieldName: description
    fieldType: TEXT
  - fieldName: statusId
    fieldType: INTEGER
  - fieldName: priorityId
    fieldType: INTEGER
  - fieldName: customerId
    fieldType: INTEGER
  - fieldName: assignedTo
    fieldType: USER
  - fieldName: createdBy
    fieldType: USER
  - fieldName: createdAt
    fieldType: DATETIME
  - fieldName: modifiedBy
    fieldType: USER
  - fieldName: modifiedAt
    fieldType: DATETIME
name: CM Case
pluralName: Cases
sourceType: DATABASE
tableName: CM_CASE
```

`statusId` and `priorityId` are FKs to reference tables (see `data-modeling.md` "Status and Other Managed Value Sets"); each FK and USER field gets its relationship.

Also in the file, each as its own section: `relationships`, `views`, `actions`, `user-filters`. Those are covered below.

## Source Configuration

Written at creation and **read-only afterwards** — `sourceType`, `tableName`, `dataSourceName`, `schema` and `typeReference` describe the record type's internal source, and no *update* endpoint changes them. Editing one on an existing object is reported at merge, not applied. Repointing an existing record type at another table is `PUT /record-types/{uuid}/source`, which reloads the whole replica and remaps every field: a deliberate operation to ask for, not something a file edit does.

The one to be clear about is `tableName`, because "read-only" is true of the update and **not** of the create: with `createTable: true` the create reads `tableName` off the request and creates a table of that name. So you may choose it, once, when you author the object — and after the merge you may not.

- `sourceType`: `DATABASE` is what a new object gets. `WEB_SERVICE`, `PROCESS` and `SALESFORCE` exist on objects you check out but cannot be created here
- `createTable`: `true` — Appian creates the DB table. `false` builds the record type on a table that already exists, which needs `tableName` and a `fieldMappings` entry per column you want as a field, and accepts no `fields`. `appian-dev new recordType` writes the `true` form; the existing-table form has to be authored by hand and is not yet exercised by a merge test
- `tableName`: `[PREFIX]_[ENTITY]`, **UPPER**_SNAKE_CASE, singular — `CM_ISSUE_LOG` for "CM Issue Log". Omit it and the server derives one from the record type's name, and a run of capitals stays one word, so "IRM Issue" becomes `IRM_ISSUE` and not `I_R_M_ISSUE`. (Appian's own API description says "snake_case", which is loose; the code upper-cases.) `appian-dev new recordType` writes the derived name into the file rather than leaving it out — a draft with no table name gets no local table, so no query over it can be tested until it has been merged. One table name per data source: `check` refuses a new record type whose table another record type in the branch already holds (`duplicate-table`, compared without case), but cannot see a table another application created
- `dataSourceName`: **holds the data source's name** — `jdbc/Appian`, `jdbc/Oracle`. A source an administrator added also has a uuid in the administration console; the create refuses that ("Requested data source not found or not available for record types"), and `appian-dev new` refuses it too, naming the name to pass.

  It is filled in for you, from the first of these that exists: the `-datasource` you passed, a record type the branch already has (checked out or drafted), the environment's only data source, or `jdbc/Appian` as a last resort. **Where the environment has several, `appian-dev new recordType` refuses and lists them** — which one a table lives in is not something a default can decide. Pass one with `-datasource <name>` (or `dataSource` on the MCP `new_object` call). `appian-dev env` lists an environment's data sources offline, by name — and `appian-dev env -refresh` reads the site again first, for a source added since the last checkout

## Field Configuration

Each item in `fields` requires:
- `fieldName` — camelCase identifier used in SAIL expressions (e.g., `firstName`, `customerId`). The database column is derived from it in UPPER_SNAKE_CASE, and on a create that derivation is the only answer — see "Column Names" below.
- `fieldType` — one of: TEXT, EXTRA_LONG_TEXT, NUMBER, INTEGER, DECIMAL, DATE, DATETIME, BOOLEAN, USER, GROUP, DOCUMENT (TIME only on custom fields; FOLDER is not a field type)

Optional:
- `isPrimaryKey` — set on exactly one field; `check` requires one and the file has nowhere to declare a second. This skill uses INTEGER
- `isUnique` — unique constraint
- `displayName`, `description`
- No `uuid`: a checked out file holds none, and an existing field is matched by its `fieldName`. Don't add one to a field you are adding — the server mints it. Changing a field's `fieldName` by hand reads as deleting it and adding another, which on a synced record type drops the column and its data; `check` refuses it (`item-identity`) and points to `appian-dev rename`.
- **To rename a field or relationship**, run `appian-dev rename <record type file> <old name> <new name>`. It keeps the uuid and rewrites every reference to it in the branch. Don't edit `fieldName` or `relationshipName` by hand: references by the old name stop resolving.
- `sourceFieldType` (e.g. `VARCHAR(255)`) is read-only: the database reports it
- `sourceFieldName` — the database column. On a create it is **not yours to choose**: see "Column Names" below

**Column length is not settable here.** A record type read returns no length for a field, so the file has no place to put one and `length:` on a field is a shape error. TEXT columns get the platform default; set an explicit length in Appian Designer.

See `references/field-types.md` for the complete field type reference.

### Column Names

A field's column is derived from `fieldName` by the platform's own rule — UPPER_SNAKE_CASE, where a **run of capitals stays one word**:

| `fieldName` | column |
|---|---|
| `id` | `ID` |
| `sortOrder` | `SORT_ORDER` |
| `isActive` | `IS_ACTIVE` |
| `customerID` | `CUSTOMER_ID` |
| `address2` | `ADDRESS2` |

**On a create you cannot choose it.** `sourceFieldName` is a real key — every field carries it on read, and `POST /record-types/{uuid}/fields` accepts it — but the create-table path never looks at it: each column of the new table is the snake-cased field name, and the value your file stated is overwritten by the derived one at the next read. `appian-dev check` warns about a field that states a different one. A column name is only the author's to choose on a field **added to a record type that already exists**, so a column you must have a specific name for is a second step: merge the record type, then add that field.

Because the derivation collapses case and separators, **two field names can be one column** — `sortOrder` and `sort_order` are both `SORT_ORDER` — and the new table can hold only one of them. `appian-dev check` reports that pair as an error, since the fix is to rename a field: the column name is not the file's to change here.

The table name is the other way round (see "Source Configuration"): the create reads `tableName` off the request, and `new recordType` writes the derived name into the file — so the file states the table, and there is nothing to predict.

**Before the first merge the branch's table already uses the DERIVED names.** A draft has no server-side columns yet, so the local data file predicts them by the same rule the create uses: seed SQL against an unmerged draft is `INSERT INTO IRM_ISSUE_STATUS (ID, LABEL, SORT_ORDER, IS_ACTIVE)`, not the camelCase field names. One insert therefore satisfies both the local store and the site, and rows seeded before the first merge are still there and still readable after it — the merge writes the same column names into the file, so the render that follows reports each field as a `map column` with no table change. (An older branch whose data file was built with the camelCase columns is brought up to the derived names by one `rename column` per field, rows included, on the first render after the upgrade.)

### USER Field Requirements

USER fields (`createdBy`, `modifiedBy`, `assignedTo`) store usernames only. Every USER field gets a MANY_TO_ONE relationship to `SYSTEM_RECORD_TYPE_USER`, named `{fieldName}User`, so the record type can reach the user's name and email. Add it without asking whenever you add a USER field — the file shape is in "Complete These Without Asking", below; constants and order: `relationship-patterns.md` "USER Field Relationships to SYSTEM_RECORD_TYPE_USER".

## Naming Conventions

- **Record type name**: `PREFIX EntityName` in Title Case, singular — `CM Case`, `CM Customer`, `CM Letter of Authorization`
- **Plural name**: Title Case, plural, no prefix — `Cases`, `Customers`, `Letters of Authorization`
- **Table name**: `[PREFIX]_[ENTITY]` in UPPER_SNAKE_CASE, singular — `CM_CASE`, `CM_CUSTOMER`, `CM_LETTER_OF_AUTHORIZATION`
- **Field names**: camelCase — `createdAt`, `assignedTo`, `customerId` (DB column auto-generated as UPPER_SNAKE_CASE)
- **Primary key**: `id`. This is a convention and not a platform rule — 372 of the 446 checked out record types in this workspace name theirs something else, and the server accepts any name. Use `id` on what you create; leave a checked out one alone (`data-modeling.md` → Primary Keys)
- **Foreign keys**: `[referencedEntity]Id` in camelCase — `customerId`, `statusId`

## Standard Field Structure

Order: primary key → business fields → foreign keys → USER fields → audit fields.

1. Surrogate PK: `id` (INTEGER, `isPrimaryKey: true`)
2. Business fields from requirements
3. Foreign key fields (INTEGER)
4. USER reference fields (`assignedTo`, `approvedBy`)
5. Audit fields (entities only, not reference/junction tables): `createdBy` (USER), `createdAt` (DATETIME), `modifiedBy` (USER), `modifiedAt` (DATETIME)

The audit-field names are a convention too, and a weaker one than the PK: of the 355 USER fields in
this workspace, 64 carry a `Username` suffix (`createdByUsername` 27, `modifiedByUsername` 26) and
they work — the suffix names the column, not the type. Write `createdBy`; do not rewrite a checked out
`createdByUsername`, and do not report one as a defect.

## Relationships

A relationship can be written as soon as both record type **files** exist, but the server validates
the target's field uuid, so it reaches the server only once the target record type has been merged. A
merge that cannot write it yet leaves it in the file and says so — so declare relationships when you
model them, and expect one extra merge rather than a second editing pass.

Both ends and the target are written by name, which is how a checkout writes them too, and the merge
resolves each one — so a relationship between two brand-new record types is writable immediately:

```yaml
relationshipName: customer
sourceRecordTypeField: customerId     # a fieldName in THIS record type
targetRecordType: ACME Customer       # the other record type's name, a draft's too
targetRecordTypeField: id             # a fieldName in the target
relationshipType: MANY_TO_ONE
```

The uuid keys (`sourceRecordTypeFieldUuid`, `targetRecordTypeUuid`, `targetRecordTypeFieldUuid`) are
for an end the branch cannot name: a system record type (`SYSTEM_RECORD_TYPE_USER`), one in an
application nobody checked out, or a name two record types in the branch share.

Write one spelling or the other, never both for the same end. Full rules:
`references/branch-basics.md`, *Naming a Sub-Object Instead of Its UUID*.

Declaring both sides is this skill's convention (a relationship is traversable only from the record type that declares it); that rule, the relationship types and naming are in `relationship-patterns.md` — "Bidirectional Relationship Rule" and "Relationship Naming".

## Updating Record Types

**Edit the checked out file** — it is the whole object the merge sends, so change what you need in it and leave the rest as it is.

**The table changes a merge makes are recorded for the release.** For a database-backed record type,
the merge to an environment that creates it with a table, adds a database field or removes one runs
DDL on the site, and appends the exact statements to `schema-changes.sql` at the branch root: the
dev site database's own SQL dialect, as the platform generated and ran it, in the order it ran, each
script captioned with its record type, field and table. That file is the schema half of the SQL a
release ships beside its export package — data migration and seed data are not in it and have to be
written separately. Custom (calculated) fields, views, actions and relationships change no table and
add nothing. See *Where a merge goes* in `branch-and-cli.md`.

## Record Views

A view is a tab on a single record — the detail page a `a!recordLink()` navigates to. Views live
in the record type's own file under `views:`, and you can add one by hand: it is merged through the
record type's views route, which is why nothing in the block is a uuid you have to invent.

```yaml
views:
  - urlStub: summary
    nameExpr: |-
      "Summary"
    uiExpr: |-
      rule!CM_CaseSummary(caseId: rv!record['recordType!Case.fields.id'])
    launchType: DIALOG
    securityMode: RULES
    securityRule: null
    visibilityExpr: ""
    header: null
    relatedActionShortcutKeys: []
```

| Key | Required | Description |
|---|---|---|
| `urlStub` | Yes | The view's key and its path segment, and what `a!recordLink(view:)` names. It is also how the view is addressed on merge — a view has no uuid. The first view's is always `summary`; any other is yours to choose (letters, digits, `_`, `-`), unique within the record type (`check` refuses a repeat, `duplicate-view-url-stub`), and the merge creates the view under it. Renaming it later is a delete and a create |
| `nameExpr` | Yes | Expression for the tab label. A literal label is a **quoted string inside the expression**: `'"Summary"'` |
| `uiExpr` | Yes | The view's interface. Normally one `rule!` call; `rv!record` is the record in scope |
| `launchType` | No | `SAME_TAB`, `NEW_TAB`, `DIALOG` |
| `securityMode` | No | `EXPRESSION` or `RULES` — which of `visibilityExpr` / `securityRule` governs access |
| `securityRule` | No | The structured rule when `securityMode: RULES`; `null` means no restriction |
| `visibilityExpr` | No | Expression governing visibility when `securityMode: EXPRESSION`. `=true()` shows it to everyone |
| `header` | No | `null`, or an object with `headerType` (`STANDARD`/`BILLBOARD`/`CARD`), `isFixed`, and a billboard/card config |
| `relatedActionShortcutKeys` | No | The `key`s of this record type's RELATED_ACTIONs, surfaced as buttons on the view; `[]` for none. An action this branch adds can be named in the same merge — the view is written once the action has its uuid. A record list action is refused here |

Only `urlStub`, `nameExpr` and `uiExpr` are needed for `appian-dev check` to pass — the rest take
platform defaults. In 497 views across twelve checked out applications, `launchType` is `DIALOG`
392 times and `SAME_TAB` 105, `securityMode` is `EXPRESSION` 402 times and `RULES` 90,
`relatedActionShortcutKeys` is empty 462 times, and `header` is `null` 439 times. So a plain
`urlStub` / `nameExpr` / `uiExpr` view with `launchType: DIALOG` is the ordinary case.

`uiExpr` is a SAIL expression, but **`appian-dev lint` does not check it yet** — only an
interface's `expression` is linted. Put the view's UI in an interface and call it from `uiExpr`
(which is what the corpus does) and the linter covers it.

## Record Actions

Record actions are process-model-backed operations surfaced in the record list (LIST_ACTION) or on individual records (RELATED_ACTION). They live in the record type file's `actions` section.

### JSON Schema

```json
{
  "displayName": "Edit Case",
  "processModelUuid": "<update-pm-uuid>",
  "actionType": "RELATED_ACTION",
  "key": "editCase",
  "visibilityExpr": "and(loggedInUser() = rv!record['recordType!Case.fields.createdBy'], rv!record['recordType!Case.fields.statusId'] = cons!CM_STATUS_OPEN_ID)",
  "contextExpr": "{record: rv!record}",
  "icon": "f044",
  "dialogWidth": "MEDIUM_PLUS"
}
```

| Field | Required | Description |
|---|---|---|
| `displayName` | Yes | Label shown to users |
| `processModelUuid` | Yes | Process model to launch |
| `actionType` | Yes | `LIST_ACTION` (record list button) or `RELATED_ACTION` (per-record action) |
| `key` | Yes | Unique within the record type; used in SAIL references (`'recordType!Case.actions.editCase'`). The site saves a second action under a key another has, and then a reference reaches only the first and a checkout cannot tell them apart, so `check` refuses it (`duplicate-action-key`) |
| `visibilityExpr` | No | SAIL expression → `true` shows the action, `false` hides it. Default: `=true()`. Uses `rv!record` for field access (RELATED_ACTION). |
| `contextExpr` | No | SAIL expression passing record data to the process model. RELATED_ACTION only. Keys map to process parameter names. |
| `icon` | No | Font Awesome hex code (e.g., `f044` = pencil, `f1f8` = trash, `f067` = plus) |
| `dialogWidth` | No | `NARROW`, `MEDIUM`, `MEDIUM_PLUS` (default), `WIDE`, `EXTRA_WIDE`, `FIT` |
| `dialogHeight` | No | `AUTO` (default), `FIT`, `SHORT`, `MEDIUM`, `TALL`, `EXTRA_TALL` |

### Action Types

| Type | Where it appears | `rv!record` available | Typical use | Typical restriction |
|---|---|---|---|---|
| `LIST_ACTION` | Button on the record list header | No | Create new records (`"key": "createCase"`, `"icon": "f067"`, no `contextExpr`) | Usually no `visibilityExpr` — any user who can see the list and initiate the process model can create |
| `RELATED_ACTION` | Per-record action on record views/grids | Yes | Edit, delete, status transitions | Edit: the owner (`loggedInUser()` compared to the owner/submitter field). Delete: admins or the owner |

### Visibility Expressions

`visibilityExpr` is one gate among several: a user sees the action only if they can see the record, can initiate the action's process model, pass any Views and Actions security configured on the record type, and the visibility expression returns true. Omitting `visibilityExpr` (or `"true()"`) removes only that last gate — it does not make the action visible to users who lack initiator rights on the process model.

| Restriction | `visibilityExpr` |
|---|---|
| Owner only | `loggedInUser() = rv!record['recordType!Case.fields.createdBy']` |
| Group only | `a!isUserMemberOfGroup(loggedInUser(), cons!CM_ADMIN_GROUP)` |
| Status only | `rv!record['recordType!Case.fields.statusId'] = cons!CM_STATUS_OPEN_ID` |
| Combined | `and(...)` of the above, as in the schema example |

More role and data checks: `security.md` "Role-Based Access Patterns".

### Context Expressions

For RELATED_ACTION, `contextExpr` passes the record into the process model. Each key in the dictionary must name a process variable with `isParameter: true` (case does not matter). The site saves any key, but a key naming no parameter makes the action fail to start for every user ("An error occurred while applying the context for the related action"). `appian-dev check` refuses one (`record-action-context`) when the context is a literal `{…}` or `a!map(…)` and the model is in the branch, including after a parameter rename in the model:

```
"contextExpr": "{record: rv!record}"
```

The process model needs a parameter named `record` typed to the record type's `typeReference`. Always set `contextExpr` on a RELATED_ACTION.

The value must also cast to the parameter's type, which nothing checks before a user launches the action. A record of one record type casts to another only when every one of its fields has a field of the same name and type there, so `rv!record` into a parameter typed as a *different* record type usually fails the launch; a record never casts to a number, a Boolean or a date, and text or a number never casts to a record. `appian-dev check` refuses these (`value-type`), and the same mismatch in a view's `uiExpr` arguments.

### Surfacing Actions After Configuration

Configuring an action does not make it appear to users — you must also place it where users can reach it:

- **LIST_ACTION** (create): auto-appears on Appian's built-in record list, which is rarely used. On a custom `a!gridField()` backed by a record type, wire it via the grid's `recordActions` parameter (a toolbar above the grid): `recordActions: a!recordActionItem(action: 'recordType!Case.actions.createCase')`.
- **RELATED_ACTION** on a **record view** (Summary View): usually surfaced via the view's `relatedActionShortcutKeys`, or `a!recordActionField()` for precise positioning. (The auto-generated related-actions tab is hidden in modern apps via `hideRelatedActionsView: true`.)
- **RELATED_ACTION** on a **custom grid** or anywhere **outside a record view**: does NOT auto-surface. For a per-row action, add a grid column whose value is `a!recordActionField(actions: a!recordActionItem(action: 'recordType!Case.actions.editCase', identifier: fv!identifier), style: "MENU_ICON")` (or `"LINKS"`). The grid's `recordActions` shows a related action in a toolbar acting on the selected row instead — that needs grid selection, and `recordActions` applies only when the grid's data is a record type. When you add a RELATED_ACTION, also update any dashboard that shows that record type in a custom grid.

Full decision guide: `appian-workflow-patterns.md` "Surfacing Record Actions on Interfaces".

### Running the Gates Locally

`appian-dev test record-types/<name>.yaml` evaluates a record type's gates over one row, with
no server: whether the user may see the row at all, which views are visible, which related actions
are, and the **context values** each of those actions would hand the process it starts. `check`
judges a literal context's keys; this prints the values, and the keys of a context a rule builds,
which `check` cannot see — a key that matches no process parameter is a failure at action launch.

```bash
appian-dev test record-types/ACME_Issue.yaml                     # the first row
appian-dev test -row 4 -user j.smith record-types/ACME_Issue.yaml
```

**A hidden view or action is a `pass`** — the verdict says the gate was *answered*, and the answer is
the `visible`/`hidden` word after it with the expression that decided it. So run it twice, once as a
user the rule admits and once as a user it does not, and read the two answers; a single green run says
nothing about whether the expression discriminates. `-user` is what moves most of them, since a gate
is usually a group membership. A row the row-level security **excludes** is reported once and the
gates are not evaluated, because every gate reads the row; `-row` is the way past that. LIST_ACTIONs
are reported not-run — they have no row to read.

This is local-only: `-on remote` is refused, because the plugin's test route evaluates an expression
you supply and a record type's gates are its own.

## User Filters

User filters let end users filter the record list via dropdowns or date pickers. Three types: `LIST_OF_VALUES`, `DATE_RANGE`, `EXPRESSION`.

Add filters after record type fields and relationships exist (step 10 in dependency order). See `references/record-type-user-filters.md` for full schemas, EXPRESSION filter examples, related record filtering, and design guidance.

## Common Pitfalls

- **Dispatching a relationship before its target record type is merged** — writing it early is fine (name each end's field instead of its uuid), but the server validates the target's field uuid, so the merge holds the relationship back and reports it until the target exists
- **Composite primary keys** — Appian supports them, but they block record events and codeless field edits, and the file has nowhere to declare a second key field; use a single INTEGER surrogate PK (named `id` by house convention)
- **Wrong field type names** — case-sensitive: TEXT, INTEGER, DATETIME (not text, integer)
- **Not looking at what exists** — list `record-types/` before adding one; the skeleton fills in `dataSourceName` either way
- **Hand-managing `versionId`** — a file holds none and a merge threads it for you; a `conflict` means the environment moved, not that you sequenced something wrongly
- **Naming a PK or a USER field against convention on something you are creating** — use `id` and `createdBy` (not `createdByUsername`). Neither is a platform rule, so a checked out `caseId` or `createdByUsername` is not a defect and must not be reported as one

## Deletes, Collisions, and What to Complete Without Asking

`references/confirmation-patterns.md` has the general rule: an edit to a record type's file is a
local change you can validate and render, so make it; a **delete** reaches the server and cannot be
undone, so it waits for the developer's explicit answer. Its "Deletes" workflow — read the file, find
what points at it, say what breaks, then merge with `deletes` — applies here. This section is the
record-type-specific detail.

### Deleting a Record Type

Before asking, gather the facts:

1. **What references it.** `appian-dev check` the branch with the file removed: every reference to it
   becomes a finding. `getObjectDependents` (DevMCP, `appian-server` skill; the uuid from
   `appian-dev uuid`) also counts references from outside the branch.
2. **Read `record-types/<Name>.yaml`.** Its `relationships`, `views`, `actions` and `user-filters`
   (the key is hyphenated) all go with it. Views may be named in `sites/` and `interfaces/` (grep for
   a view's `urlStub`); actions may be named in interfaces or process models.
3. **Grep every *other* record type file for `targetRecordType: <its name>`** (and its uuid, for a
   reference the branch could not name). A relationship pointing *at* it is declared in the other
   file, not this one, and will be left dangling.
4. **Whether there is data to lose** — the branch's rows (`data/`), or `listRecordData` (DevMCP).

Tell the developer the dependents per type and what each will do (an interface gets "Unknown record
type"; a rule fails validation), which relationships on other record types break, and the data
situation — **the database table is preserved, and the rows stay in it**, but nothing in Appian can
reach them. The next record type built on that table adopts the rows, which is a surprise worth
naming out loud.

### Deleting a Field

Search the branch for the field's name: references to it are by name
(`recordType!Order.fields.status`, `sourceRecordTypeField: status`). Search for its uuid as well
(`appian-dev uuid` does not print a field's, so take it from a braced reference if one turns up): a
reference the branch could not name stays braced.

- `relationships`, in this file and in every other record type file: used as
  `sourceRecordTypeFieldUuid` (the FK) or `targetRecordTypeFieldUuid` (the PK)? Then the relationship
  has to go first.
- `titleExpression` in this file — a reference here breaks the record's title everywhere.
- `views` — a displayed field leaves an empty column behind.
- Security expressions: covered by the greps where the field appears literally, but a field reached
  through a rule or a constant will not appear. Tell the developer it needs manual verification rather
  than implying the search was complete.

For a CDM-backed record type this **drops the database column and the data in it**. Say that in the
question; it is the part that cannot be walked back. A field nothing uses still gets a yes/no
confirmation. The merge records the `DROP` it ran in `schema-changes.sql`, so a release replaying
that file drops the column in production too — say that as well.

### Deleting a Relationship

HIGH risk when it is the only navigation path between the two record types. Check for the reverse
half (MANY_TO_ONE ↔ ONE_TO_MANY): deleting one side leaves navigation one-way, so when the pair
exists, propose deleting both, and say which direction survives if the developer keeps one.

### Name Collisions

Record type names **do not have to be unique** — the site accepts two of one name, in one application
or across two. What a duplicate costs is in the branch: two record types of one name make a by-name
`recordType!` reference ambiguous, and `check` refuses it. So list `record-types/` before
`new_object`. An exact match, or a same-prefix name with a related purpose ("PM Status" vs "PM
Priority"; "PM Case" vs "PM CaseStatus"), is worth a question: use the existing one, or pick another
name. A record type of the same name in a different application is not a collision.

Fields are scoped to their record type, so the `fields` section of that one file is the check —
including custom fields, which live in the same section (`isCustomField: true`) and share the name
space. A duplicate field name is refused, not merely inadvisable.

### Complete These Without Asking

Do these and say what you did.

**A USER field needs a MANY_TO_ONE to `SYSTEM_RECORD_TYPE_USER`.** Append it to the same file's
`relationships`:

- `relationshipType`: `MANY_TO_ONE`
- `sourceRecordTypeField`: the USER field's **name**. There is no `sourceRecordTypeUuid` key: the
  relationship's owner is the file it sits in
- `targetRecordTypeUuid`: `SYSTEM_RECORD_TYPE_USER`
- `targetRecordTypeFieldUuid`: `SYSTEM_RECORD_TYPE_USER_FIELD_username`
- `relationshipName`: `{fieldName}User` — `assignedTo` → `assignedToUser`
- No `relationshipUuid`: the server mints it, and a file never shows it — a relationship is matched
  by its `relationshipName`

Do not ask whether to add it. Report it: "added `assignedToUser` → User (MANY_TO_ONE)".

**A MANY_TO_ONE gets its reverse ONE_TO_MANY** — this skill's convention, not a platform rule. A
relationship is traversable only from the record type that declares it, so the reverse goes in the
target's own file, pointing back at the source, and is traversable once that file is merged —
`relationship-patterns.md` "Bidirectional Relationship Rule".

**Sample data** — don't add it; say none was added (see "Sample Data" below).

## Title Expression

Set a title expression after creating a record type to define the text shown in record links and headers.

**Format:**
```
rv!record['recordType!RecordTypeName.fields.fieldName']
```

**Construction:** the record type's exact name (including spaces) from the top of its file, and the
title field's `fieldName` (`label` for reference tables, `title`/`name` for entities). Written by name, as
above; the merge adds the uuids, including for a field this same edit adds.

**Common mistakes:**
- ❌ `rf!label` — wrong prefix
- ❌ Using database column name (`LABEL`) instead of field name (`label`)
- ❌ Missing spaces in record type name ("CMCaseStatus" vs "CM Case Status")

## Adding Several Relationships at Once

Add them all to the `relationships` section in one edit and merge once. You do not have to sequence them yourself.

Every record-type sub-resource write validates `versionId` and bumps it, so these writes cannot be batched or reordered — but `merge_branch` does that threading for you: it diffs your file against the environment, issues one write per changed item in order, and carries each response's new `versionId` into the next request. An unchanged section costs nothing.

Two consequences:

- **There is no `versionId` to manage.** It is the concurrency check, and the merge sends the version it read; a file holds none, and one an older checkout left in a file is ignored (`appian-dev fmt` removes it)
- A `conflict` outcome means the *environment* moved since your checkout, not that you sequenced something wrongly. `diff` with `attribute=true` shows which side changed each field

## Sample Data

Sample data is optional — an empty record type is valid. After creating a database-backed record
type, don't add data and don't ask; say that none was added and what would add some:

```
Created [RecordTypeName] with [N] fields. No sample data added; say "add sample data" for
15-20 records with a realistic distribution, or name a count.
```

When the developer asks, apply the defaults below instead of asking. Write the rows into the
branch's data store, into the table the record type's `tableName` names, then
`push_data rows=true recordTypes=[<uuid>]` to put them on the server. Two things follow from doing it
that way round: the locally rendered page shows the sample data straight away, because the store is
what it queries; and `push_data dryRun=true` reports the insert count before anything is written,
which is the count to report back. Rows written as a row file, `data/<scenario>/rows/<uuid>.csv`,
work the same way: local runs read that file ahead of the table, and `push_data` sends from it and
names it as the source in its report.

### Defaults

| Table | Quantity | Variety |
|---|---|---|
| Reference table | All its values (3-10, the complete vocabulary, e.g. `CASE_STATUS`: Created, Assigned, Approved, Closed; `PRIORITY`: Low, Medium, High, Critical). Each row: `id` (auto), `label`, `sortOrder` (1, 2, 3...), `isActive` (true) | — |
| Primary entity | 15-20 diverse, realistic records (e.g. maintenance requests titled "HVAC System Failure", "Water Leak") | 3-4 per status/priority, spread over 3-6 months, 2-4 per assignee, realistic value ranges ($50-$5000, not all $100) |
| Junction table | 20-30 links | Varied patterns — some students in 2-3 courses, dates across 2-3 semesters |

By field type: TEXT gets realistic names/descriptions; INTEGER sequential ids or reasonable numbers; DATETIME recent dates with realistic spacing; FK fields reference existing target records; USER fields real usernames (below).

### Sample Data Decision Rules

Ask only when there is a genuine blocking issue or ambiguity.

- **Quantity.** An explicit count ("Add 10 sample employees") wins — a specified count may not vary every distribution dimension. No count → the defaults above; don't ask "How many sample records?"
- **Distribution.** "Add sample data" or "add realistic data" → the variety above; don't ask what distribution. A specified distribution ("Add 5 high priority cases") → follow it (all same priority).
- **Only the requested table.** Don't populate related tables automatically: "add sample projects" populates Project only, even if `Project.tasks` exists.
- **FK target table HAS DATA** → reuse it: read its rows from the branch's data store and distribute FK values across the existing records (e.g. 15 cases across 4 statuses). Don't create more target records.
- **FK target table is EMPTY — blocking.** Say which table (and which field references it) is empty and offer: (1) the developer provides the values, (2) standard values (e.g. Created, Assigned, Approved, Closed for a status), (3) skip sample data for now. Options 1 and 2 create the target records first, then the source records. Ask because the developer may have specific domain values ("Draft, Review, Published").
- **USER field values.** Take real usernames — the branch's `data/<scenario>/data.sqlite` store has a `user_profile` table of them once the checkout filled it, or `listRecordData(uuid="SYSTEM_RECORD_TYPE_USER", limit=20)` — and distribute them across the records. Never fabricate usernames ("user1", "admin", "john.doe"): an unknown username stores but resolves to nothing, so the user relationship has nothing to traverse. Where the spec names people by email, look each username up by email (`relationship-patterns.md` *When People Are Named by Email*). Never cut it out of the address.
- **Which table.** If several record types were created in the conversation and the developer says "add sample data" without naming one, ask which (listing each with its kind — reference table, entity — plus an "all, in dependency order" option). With one table there is no ambiguity. Populate in dependency order: reference tables before entities.

---

## Custom (Calculated) Record Fields

A custom field is an expression-based field not backed by a database column. Add one by appending an item to the `fields` section of `record-types/<Name>.yaml`:

```yaml
- fieldName: fullName
  fieldType: TEXT
  isCustomField: true          # this is what routes the merge to the custom-field endpoint
  calculationType: SYNC_TIME
  expression: "..."
```

**Required on the item:** `expression`, `isCustomField: true`, `calculationType` (`REAL_TIME` | `SYNC_TIME`), `fieldType`. Omit `uuid` — the server mints it, and the file never shows it.

`isCustomField` is not decoration: it decides which endpoint the merge uses, and a custom field sent to the database-field endpoint is rejected with a 400. It is read-only on an existing field — you cannot convert a stored field into a custom one by flipping it.

### Decision: SYNC_TIME vs REAL_TIME

| Use Case | calculationType | Syntax |
|----------|----------------|--------|
| Concat fields from same record | SYNC_TIME | `rv!record[...]` + standard functions |
| Conditional labels from same record | SYNC_TIME | `a!match()`, `if()` |
| Related record fields (through a relationship) | REAL_TIME | `a!customField*()` functions |
| Date calculations with today() | REAL_TIME | `a!customFieldDateDiff()` |
| Aggregations of related records (COUNT, SUM, …) | — | Not available through the API; see "Aggregate Related Record Fields" below |

### SYNC_TIME Rules

**ALLOWED:**
- `rv!record['recordType!<RecordName>.fields.<fieldName>']`
- Standard SAIL functions: `if()`, `concat()`, `index()`, `a!defaultValue()`, `a!match()`, arithmetic
- Referencing other SYNC_TIME custom fields on the same record type

**FORBIDDEN:**
- ❌ Referencing REAL_TIME custom fields — their values are not materialized in the database and will be null at sync time
- ❌ `a!customField*()` functions
- ❌ Related records (no `.relationships.` traversal)
- ❌ `today()` / `now()`

### REAL_TIME Rules

**ALLOWED:**
- `'recordType!<RT>.fields.<field>'` (single-quoted; the merge adds the uuids)
- `'recordType!<RT>.relationships.<rel>.fields.<field>'`
- `a!customField*()` functions (REQUIRED — must use at least one)
- `today()`, `now()`, `fv!value`, literal values

**FORBIDDEN:**
- ❌ `rv!record[...]` — SYNC_TIME only
- ❌ `local!x` — not supported
- ❌ **ANY function that does not start with `a!customField`** — this includes `if()`, `concat()`, `count()`, `sum()`, `average()`, `length()`, `index()`, `a!defaultValue()`, `a!match()`, and ALL other standard SAIL functions. The ONLY callable functions are the `a!customField*()` functions listed below, plus `today()` and `now()` as literal values.
- ❌ Positional arguments — ALL parameters MUST be named

### Available `a!customField*()` Functions

The table lists each function's complete set of parameters — no other parameters exist. All are named (no positional arguments). An *array* parameter takes a list in `{ }`; a *scalar* takes one value. A value can be a field reference, a nested `a!customField*()` call, or a literal unless stated otherwise.

| Function | Parameters | Constraints |
|---|---|---|
| `a!customFieldDateDiff` — date difference | `startDate`, `endDate` (required: DATE/DATETIME field, nested function, `today()` or `now()`); `interval` (optional: `"DAY"` default, `"HOUR"`, `"MINUTE"`, `"SECOND"`) | At least one of `startDate`/`endDate` must be a field reference or nested function — `today()`/`now()` in both is rejected. See "Date Intervals" |
| `a!customFieldDefaultValue` — null fallback | `value` (required: field or nested function to check); `default` (required: literal, field ref, or `today()`/`now()`) | |
| `a!customFieldConcat` — concatenate | `value` (required, array of fields, string literals, nested functions) | 2-10 values |
| `a!customFieldSum` | `value` (required, array of numeric fields or nested functions) | |
| `a!customFieldSubtract` | `value1`, `value2` (required, scalar; `value2` is subtracted from `value1`) | |
| `a!customFieldMultiply` | `value` (required, array of numeric fields or nested functions) | |
| `a!customFieldDivide` | `numerator`, `denominator` (required, scalar) | `denominator` must not be zero |
| `a!customFieldMatch` — conditional mapping | `value` (required, scalar); repeating `equals` (scalar number or string) or `whenTrue` (one `a!customFieldCondition(...)`), each followed by `then` (scalar result); `default` (required, scalar) | `equals` is always a SINGLE value, never an array. Do not nest one `a!customFieldMatch` inside another — use flat `whenTrue`/`then` pairs, checked in order, first match wins. For `<=`, `>=`, `<`, `>`, `between`, `in`, use `whenTrue`, not a made-up parameter name |
| `a!customFieldCondition` — condition inside `whenTrue` | `field` (required: `fv!value` for the parent match's value, or a field reference); `operator` (required: `"="`, `"<>"`, `">"`, `">="`, `"<"`, `"<="`, `"between"`, `"in"`, `"not in"`, `"is null"`, `"not null"`, `"starts with"`, `"includes"`); `value` (required) | `value` must be a **literal** — not a record field, related field or custom field function. A scalar for most operators, `{lower, upper}` for `"between"`, `{v1, v2, ...}` for `"in"`/`"not in"` |
| `a!customFieldLogicalExpression` — AND/OR | `operator` (required: `"AND"` or `"OR"`); `conditions` (required, array of `a!customFieldCondition(...)`) | |

Examples:

```
a!customFieldMatch(
  value: 'recordType!Case.fields.statusId',
  equals: 1,
  then: "Active",
  equals: 2,
  then: "Closed",
  default: "Unknown"
)
```

```
a!customFieldMatch(
  value: a!customFieldDateDiff(
    startDate: 'recordType!Case.fields.createdAt',
    endDate: now(),
    interval: "DAY"
  ),
  whenTrue: a!customFieldCondition(field: fv!value, operator: "<=", value: 7),
  then: "This Week",
  whenTrue: a!customFieldCondition(field: fv!value, operator: "<=", value: 30),
  then: "This Month",
  default: "Older"
)
```

```
a!customFieldConcat(value: {'recordType!Case.fields.title', " - ", 'recordType!Case.relationships.customer.fields.name'})
a!customFieldLogicalExpression(
  operator: "AND",
  conditions: {
    a!customFieldCondition(field: fv!value, operator: ">=", value: 0),
    a!customFieldCondition(field: 'recordType!Case.fields.statusId', operator: "in", value: {1, 2})
  }
)
```

### Error Handling (Validation Happens at Merge)

A custom field's expression is validated by the server when the field is written, not by the local layers: `appian-dev check` checks the file's shape, and its referential layer sees any uuid inside the expression, but the resolution layer reads only an object's own top-level `expression` — a custom field's is not one of them. So the first real answer comes from `merge_branch`. A record type merge is **not atomic** — each section item goes to its own endpoint — so a rejected custom field can leave earlier changes already written. The failure detail says which parts were merged ("partially merged: ..."). Read it before retrying: re-sending the whole file is safe, but assuming nothing happened is not.

**Common errors and fixes:**
- "Function 'count' is not supported in custom field expressions" → use only `a!customField*()` functions
- "Expression validation failed: ..." → syntax error or hallucinated parameter, re-read the function signatures above
- "Expression contains unresolvable field or relationship references" → a name or uuid that matches nothing; re-read the name from the `fields` or `relationships` section of the record type's file

### Limits

- Max 100 total fields, max 40 custom fields per record type
- Real-time: max 5 relationship levels deep
- Custom fields cannot be primary keys

### Common Pitfalls

- **`daysbetween()` does not exist** — use `a!customFieldDateDiff()` for REAL_TIME
- **`today()`/`now()` are REAL_TIME only** — do not use in SYNC_TIME
- **Write fields and relationships by name** — the record type's file holds no uuids to read, and a uuid you write is one nothing checks for you; never fabricate one

### Date Intervals (Critical)

When both `startDate` and `endDate` are DATE values (a DATE field, or `today()`), `interval` must be `"DAY"` — `"HOUR"`, `"MINUTE"` and `"SECOND"` are rejected because a date has no time component. For finer intervals, at least one side must be a DATETIME value (a DATETIME field, or `now()`).

```
/* WRONG — both sides are DATE, so only "DAY" is allowed */
a!customFieldDateDiff(startDate: 'recordType!Case.fields.dueDate', endDate: today(), interval: "HOUR")

/* CORRECT — DATETIME field with now() for hours */
a!customFieldDateDiff(startDate: 'recordType!Case.fields.createdAt', endDate: now(), interval: "HOUR")
```

Mixing a DATE with a DATETIME is not rejected. Pair DATETIME fields with `now()` when you want the difference measured to the current moment, and DATE fields with `today()`.

### Aggregate Related Record Fields (Limitation)

Aggregation custom fields (COUNT, SUM, AVG, MIN, MAX of related records) use an internal template pathway that is **not available via the custom field expression API**. These can only be created through the Appian Designer UI using the "Aggregate Related Record Fields" template.

**If a user requests an aggregation field:** Inform them it must be created manually in Appian Designer and provide the details they'll need:
- Which record type to add it to
- Which one-to-many relationship to traverse
- Which field on the related record to aggregate
- Which function (COUNT, SUM, AVG, MIN, MAX)
- Any filters to apply
