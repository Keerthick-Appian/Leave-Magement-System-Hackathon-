# Relationship Patterns Reference

## Table of Contents

- [What a Relationship Is, in the Files](#what-a-relationship-is-in-the-files)
- [Bidirectional Relationship Rule](#bidirectional-relationship-rule)
- [One-to-Many](#one-to-many)
- [Many-to-Many via Junction Tables](#many-to-many-via-junction-tables)
- [Self-Referential Relationships](#self-referential-relationships)
- [One-to-One Relationships](#one-to-one-relationships)
- [Reference Table Relationships](#reference-table-relationships)
- [Relationship Naming](#relationship-naming)
- [Turning a TEXT Field Into an FK](#turning-a-text-field-into-an-fk)
- [USER Field Relationships to SYSTEM_RECORD_TYPE_USER](#user-field-relationships-to-system_record_type_user)

Field names follow `data-modeling.md`: camelCase, primary key `id`, foreign key `[referencedEntity]Id`.

## What a Relationship Is, in the Files

A relationship is an item in a **record type file's `relationships` list**, and there is one file
per record type under `record-types/`. There is no separate schema document, no `entity:` or
`attributes:` section, and **no foreign-key declaration**: a foreign key in Appian is an ordinary
`INTEGER` field plus a `MANY_TO_ONE` relationship that names it. Nothing enforces the FK but the
relationship.

Every item allows exactly these keys, and `appian-dev check` refuses any other:

| Key | What it is |
|---|---|
| `relationshipName` | the name you traverse by — `recordType!Case.relationships.customer`. Letters and digits only (no underscore), and not the name of one of the record type's fields: the site refuses either |
| `relationshipType` | `MANY_TO_ONE`, `ONE_TO_MANY` or `ONE_TO_ONE`, which the two fields' uniqueness decides: a `MANY_TO_ONE` starts on a non-unique field and ends on a unique one (usually the target's identifier), a `ONE_TO_MANY` the reverse, and a `ONE_TO_ONE` joins two unique fields. The two fields are of one type (TEXT and EXTRA_LONG_TEXT count as one, as do NUMBER and DECIMAL; a DOCUMENT field may join Document's id). The record type designer refuses anything else and the site's write route does not, so `check` refuses a relationship you add or change that breaks either (`relationship-join`). A `ONE_TO_MANY` or `ONE_TO_ONE` that breaks it also makes the site refuse every Delete Records that can reach it — the whole delete, whether or not it cascades — while a local run deletes fine (`delete-relationship-uniqueness`) |
| `sourceRecordTypeField` | the **name** of the field on *this* record type |
| `sourceRecordTypeFieldUuid` | that field's uuid instead — only where a name cannot say which field |
| `targetRecordType` | the other record type's **name**, a draft's too |
| `targetRecordTypeUuid` | its uuid instead, for a record type this branch does not hold (`SYSTEM_RECORD_TYPE_USER`) |
| `targetRecordTypeField` | the **name** of the field on the *other* record type |
| `targetRecordTypeFieldUuid` | that field's uuid instead — for a system record type's field (`SYSTEM_RECORD_TYPE_USER_FIELD_username`) or one the branch does not hold |
| `relationshipUuid` | not in a file: the server mints it, and a relationship is matched by its `relationshipName` — rename one with `appian-dev rename`, never by editing the name, which is a delete and a create |
| `updateBehavior` | `CASCADING` or `NON_CASCADING`: whether a write to these records also writes the related ones. Leave it out of a new relationship to get what the record type designer would store — `CASCADING` for a `ONE_TO_MANY`, and for a `ONE_TO_ONE` from this record type's identifier to a field of the target that is not its identifier; `NON_CASCADING` for a `MANY_TO_ONE` and any other `ONE_TO_ONE`, and wherever a view or a custom field is involved. Write it only to choose otherwise where the designer offers a choice; `check` refuses a value the designer could not give (`relationship-update-behavior`), or one the site's plugin would not store (`update-behavior-not-stored`) |

Write the `…Field` name form or the `…FieldUuid` form, **never both for the same end** — a file
carrying both is refused rather than reconciled (`branch-basics.md`). The name form is what a
checkout writes and the one to use: no field in a file has a uuid.

Two conventions in the examples below, both worth copying. Keys are in **alphabetical order**,
because that is what a checkout writes and what `appian-dev fmt` produces. And there are **no `#`
comments of your own**: `fmt` refuses a file carrying one rather than stripping it, so a comment
you add is a file that stays unformatted. The **caveat header** a checked out file opens with is
the exception and is not yours to manage — `fmt` writes that one itself, adding it when it is
missing and replacing it when it is stale (`branch-basics.md`, "The caveat header").

Both a relationship and its FK field are needed — a relationship without an FK field, or an FK
field without a relationship, is incomplete.

## Bidirectional Relationship Rule

This skill declares every relationship in both directions — entities, reference tables and junction
tables alike. That is our convention, not a platform requirement: a one-sided relationship is valid
and works in its own direction. It matters because a relationship belongs to the record type that
declares it and is traversable only from that record type — `Case.customer` lets Case queries read
customer fields, but Customer cannot reach its cases until Customer declares the `ONE_TO_MANY`.
Declaring both sides up front means either direction is available when an interface or query needs
it.

The record type with the FK field is the "many" side and declares `MANY_TO_ONE`; the referenced
record type is the "one" side and declares `ONE_TO_MANY`.

Complete the reverse side without asking: after adding a `MANY_TO_ONE` (e.g. `Task.project`), add
the `ONE_TO_MANY` to the target's file pointing back, with the pluralized name (`tasks`), and tell
the user both were added. Ask only for information you cannot infer, such as a reverse name that
isn't obvious (suggest the pluralized name). Don't ask "Should I add the reverse relationship?"

## One-to-Many

The most common pattern. The child holds the FK field and the `MANY_TO_ONE`; the parent has only the `ONE_TO_MANY`, no FK field.

### Child Side (Many)

Has both the FK field and the `MANY_TO_ONE`. `record-types/IRM_Case.yaml`:

```yaml
createTable: true
dataSourceName: jdbc/Appian
fields:
  - fieldName: id
    fieldType: INTEGER
    isPrimaryKey: true
  - description: FK to IRM Customer
    displayName: Customer
    fieldName: customerId
    fieldType: INTEGER
name: IRM Case
pluralName: Cases
relationships:
  - relationshipName: customer
    relationshipType: MANY_TO_ONE
    sourceRecordTypeField: customerId
    targetRecordTypeField: id
    targetRecordType: IRM Customer
sourceType: DATABASE
tableName: IRM_CASE
```

`targetRecordType` names the other record type, merged or still a draft: the merge resolves the name
to its uuid and holds the relationship back until the target exists, so you do not have to wait for
one to write the other.

### Parent Side (One)

Has only the `ONE_TO_MANY` — no FK field, since the FK lives on the child.
`record-types/IRM_Customer.yaml`:

```yaml
relationships:
  - relationshipName: cases
    relationshipType: ONE_TO_MANY
    sourceRecordTypeField: id
    targetRecordTypeField: customerId
    targetRecordType: IRM Case
```

Note that `source` and `target` swap places: on the parent, `sourceRecordTypeField` is the parent's
own PK and `targetRecordTypeField` is the child's FK. Both halves name the same two columns; which
one is "source" depends on whose file you are in.

## Many-to-Many via Junction Tables

Implement many-to-many relationships through a junction record type. Never put multi-valued data
directly in a column.

### Junction Record Type

An ordinary record type with a surrogate PK and two FKs, holding a `MANY_TO_ONE` to each side.
`record-types/IRM_Case_Tag.yaml`:

```yaml
createTable: true
dataSourceName: jdbc/Appian
description: Many-to-many between cases and tags
fields:
  - fieldName: id
    fieldType: INTEGER
    isPrimaryKey: true
  - description: FK to IRM Case
    displayName: Case
    fieldName: caseId
    fieldType: INTEGER
  - description: FK to IRM Tag
    displayName: Tag
    fieldName: tagId
    fieldType: INTEGER
name: IRM Case Tag
pluralName: Case Tags
relationships:
  - relationshipName: case
    relationshipType: MANY_TO_ONE
    sourceRecordTypeField: caseId
    targetRecordTypeField: id
    targetRecordType: IRM Case
  - relationshipName: tag
    relationshipType: MANY_TO_ONE
    sourceRecordTypeField: tagId
    targetRecordTypeField: id
    targetRecordType: IRM Tag
sourceType: DATABASE
tableName: IRM_CASE_TAG
```

### Connected Record Types

Both sides declare a `ONE_TO_MANY` to the junction record type. In
`record-types/IRM_Case.yaml`:

```yaml
relationships:
  - relationshipName: caseTags
    relationshipType: ONE_TO_MANY
    sourceRecordTypeField: id
    targetRecordTypeField: caseId
    targetRecordType: IRM Case Tag
```

and in `record-types/IRM_Tag.yaml`:

```yaml
relationships:
  - relationshipName: caseTags
    relationshipType: ONE_TO_MANY
    sourceRecordTypeField: id
    targetRecordTypeField: tagId
    targetRecordType: IRM Case Tag
```

Appian has no many-to-many relationship type, so there is no `Case.tags` — reaching a case's tags
is a two-hop traversal through the junction, `case.caseTags.tag`. Name each half for what it
actually points at (the junction) rather than for what you wish it pointed at, or the traversal you
write will not match the name you read.

### Junction Table Naming

- Record type name: `[Prefix] [Entity1] [Entity2]` — `IRM Case Tag`
- `tableName`: `[PREFIX]_[ENTITY1]_[ENTITY2]` in UPPER_SNAKE_CASE
- Primary key: `id`; FK fields: `[entity1]Id` and `[entity2]Id`

### When to Create a Junction Table

Create one when:
- "Select multiple [items] from a list" where the items are a separate entity
- "Assign [entities] to multiple [other entities]"
- Many-to-many relationships between distinct business entities
- The relationship itself has temporal attributes, status, or business rules

Do not create one when:
- Requirements use singular language ("assign case to worker") — use a simple FK
- No domain precedent for many-to-many exists
- When in doubt, use a simple FK — it's easier to upgrade to a junction table later

### Additional Fields on Junction Record Types

By default a junction record type has only the surrogate PK and the two FKs (3-7 fields in total).
Add attributes only when requirements explicitly mention them:

- **Temporal**: `assignedDate`, `removedDate`, `effectiveDate` — when the relationship has a lifecycle
- **Audit**: `createdBy` (USER), `createdAt` (DATETIME) — when who/when matters for compliance
- **Metadata**: `isPrimary`, `sortOrder`, `notes` — when the relationship itself has properties

### Junction Table Uniqueness

A composite `UNIQUE(caseId, tagId)` is what you want, and **a record type file cannot declare
one**: `isUnique` is a per-field flag, and there is no key for a multi-column constraint. So a
`createTable: true` junction table has no composite unique constraint, and duplicate pairs are
prevented by the writing expression (query for the pair before inserting), not by the database.
Adding the constraint to the table itself is a DBA change outside this API (see `data-modeling.md`
"Unique Constraints").

## Self-Referential Relationships

For hierarchies where a record type references itself (parent/child, manager/subordinate, category
trees). Both halves live in the same file, and `targetRecordType` is the record type's own name.
`record-types/IRM_Case.yaml`:

```yaml
fields:
  - fieldName: id
    fieldType: INTEGER
    isPrimaryKey: true
  - description: FK to the parent case; null on a root case
    displayName: Parent Case
    fieldName: parentCaseId
    fieldType: INTEGER
relationships:
  - relationshipName: parentCase
    relationshipType: MANY_TO_ONE
    sourceRecordTypeField: parentCaseId
    targetRecordTypeField: id
    targetRecordType: IRM Case
  - relationshipName: childCases
    relationshipType: ONE_TO_MANY
    sourceRecordTypeField: id
    targetRecordTypeField: parentCaseId
    targetRecordType: IRM Case
```

- The FK field must be nullable so a root record — one with no parent — can exist. A record type
  file has no `required` key — nullability comes from the column, and a `createTable: true` column
  is nullable unless it is the PK, so there is nothing to write. Enforce "must have a parent" in the
  form, not here.
- FK field name: `parent[Entity]Id`.
- Both halves point at the same record type, so there is no second object to wait for: the create
  withholds both halves and writes them once the record type and its fields have uuids — one
  `merge_branch`, no second call.
- Add only when requirements explicitly mention a hierarchy, or the entity is inherently
  hierarchical (Category, Department). Never suggest one speculatively — it adds significant
  complexity.

## One-to-One Relationships

Use when separating sensitive data, optional attribute groups, or when 1:1 related data has 4+ fields.

| Fields (excluding PK/FK) | Action |
|---|---|
| 1-3 fields | Keep inline on the parent record type |
| 4+ fields | Consider a separate record type with a 1:1 relationship |

Reasons to separate:
- **Sensitive data**: isolate PII or confidential fields into a record type with its own security,
  since security is per record type and there is no per-field permission
- **Optional attribute groups**: a large set of optional fields that only some records use
- **Performance**: separate rarely-queried fields from frequently-queried ones

### Side With FK

`record-types/IRM_Case_Confidential.yaml`, which holds the FK and marks it unique:

```yaml
createTable: true
dataSourceName: jdbc/Appian
fields:
  - fieldName: id
    fieldType: INTEGER
    isPrimaryKey: true
  - description: FK to IRM Case, unique so at most one confidential row exists per case
    displayName: Case
    fieldName: caseId
    fieldType: INTEGER
    isUnique: true
name: IRM Case Confidential
pluralName: Case Confidentials
relationships:
  - relationshipName: case
    relationshipType: ONE_TO_ONE
    sourceRecordTypeField: caseId
    targetRecordTypeField: id
    targetRecordType: IRM Case
sourceType: DATABASE
tableName: IRM_CASE_CONFIDENTIAL
```

`isUnique: true` on the FK field is what makes it a 1:1 rather than a 1:many. It is a per-field
flag and it is real — unlike the composite constraint a junction table wants.

### Side Without FK

`record-types/IRM_Case.yaml` needs no extra field, only the reverse half:

```yaml
relationships:
  - relationshipName: caseConfidential
    relationshipType: ONE_TO_ONE
    sourceRecordTypeField: id
    targetRecordTypeField: caseId
    targetRecordType: IRM Case Confidential
```

Both halves are `ONE_TO_ONE`; there is no "one" and "many" side to distinguish. What distinguishes
them is which file they sit in and therefore which field is `source`.

## Reference Table Relationships

A reference table stores a controlled vocabulary — statuses, priorities, types. It is an ordinary
record type; what makes it a reference table is its shape (`data-modeling.md` "Reference Tables")
and the fact that other record types FK into it. In the files, `record-types/IRM_Case_Status.yaml`:

```yaml
createTable: true
dataSourceName: jdbc/Appian
description: Status values for cases
fields:
  - fieldName: id
    fieldType: INTEGER
    isPrimaryKey: true
  - description: Display value, shown in dropdowns and on the record
    displayName: Label
    fieldName: label
    fieldType: TEXT
  - description: Display order in dropdowns
    displayName: Sort Order
    fieldName: sortOrder
    fieldType: INTEGER
  - description: Soft delete flag; inactive values are hidden from dropdowns
    displayName: Active
    fieldName: isActive
    fieldType: BOOLEAN
name: IRM Case Status
pluralName: Case Statuses
sourceType: DATABASE
tableName: IRM_CASE_STATUS
titleExpression: rv!record['recordType!IRM Case Status.fields.label']
```

Three things a record type file cannot say, so do not look for keys for them:

- **A column length.** There is no `max_length`. A `TEXT` column gets the platform's default (Text, up to 255 characters);
  `EXTRA_LONG_TEXT` is the separate type for a long field.
- **Not null.** There is no `required`. Enforce it in the form and in the writing expression.
- **The rows.** The known values (`New`, `In Progress`, `Resolved`, `Closed`) are **data**, not
  schema, and nothing in this file carries them. Seed them after the record type is merged — see the
  sample-data guidance in `record-types.md`.

The display field is **`label`** — the four fields above are `data-modeling.md`'s reference table
structure ("Reference Tables"), and `label` is what a reference table's `titleExpression` points at
and what a dropdown's `labelField` reads.

Checked out applications do not agree on this: over 66 reference-table-shaped record types in twelve real
applications the display column is `label` 8 times, `name` 7, `description` 18, and something
domain-specific in the rest. So **read the record type's file before writing an expression against
it** rather than assuming either spelling — `label` is what to write in a new application, not what
to expect in an existing one.

The entity holds the FK and the `MANY_TO_ONE` (`Case.statusId → Case Status.id`, named `status`). The
reference table declares a `ONE_TO_MANY` back to every record type that FKs into it — one item per
referencing record type, all in its own file:

```yaml
relationships:
  - relationshipName: cases
    relationshipType: ONE_TO_MANY
    sourceRecordTypeField: id
    targetRecordTypeField: statusId
    targetRecordType: IRM Case
  - relationshipName: orders
    relationshipType: ONE_TO_MANY
    sourceRecordTypeField: id
    targetRecordTypeField: statusId
    targetRecordType: IRM Order
```

### Entity-Scoped vs. Shared Reference Tables

| Pattern | When to Use | Example |
|---|---|---|
| Entity-scoped: `[Prefix] [Entity] Status` | Default — use for most reference tables | IRM Case Status, IRM Order Status |
| Shared: `[Prefix] Priority` | Only when 3+ record types from different functional areas use the same values | IRM Priority (used by Case, Order, Ticket) |

### Hierarchical Reference Tables

A reference table may FK into a parent reference table, the same way any child does — e.g.
`IRM Carrier Product.carrierId → IRM Carrier.id` with a `MANY_TO_ONE` named `carrier`, where both
are reference tables. A reference table with an FK to an *entity* record type is likely misclassified and
should be an entity instead.

## Relationship Naming

Relationship names live in the same camelCase space as field names. Record type names below drop
the application prefix before camelCasing.

| Relationship | Rule | Examples |
|---|---|---|
| MANY_TO_ONE | Drop the `Id` suffix from the FK field | `customerId` → `customer`, `caseStatusId` → `caseStatus`, `parentCaseId` → `parentCase` |
| ONE_TO_MANY to an entity | Pluralize the target record type, camelCase | IRM Case → `cases`, IRM Case Note → `caseNotes`, IRM Category → `categories`, IRM Address → `addresses` |
| ONE_TO_MANY to a junction | Name it for the junction it points at; the far side is a second hop | IRM Case → IRM Case Tag: `caseTags`, reached as `case.caseTags.tag`; IRM Order → IRM Order Product: `orderProducts` |
| ONE_TO_ONE, side with the FK | Same as MANY_TO_ONE | `caseId` → `case` |
| ONE_TO_ONE, side without the FK | Target record type, camelCase, singular | IRM Case Confidential → `caseConfidential` |
| Self-referential inverse | Semantic plural | `parentCase` → `childCases`, `manager` → `subordinates`, `parentCategory` → `childCategories` |
| USER field | `{fieldName}User` | `assignedTo` → `assignedToUser` (see below) |

camelCase from a record type name: split on spaces, lowercase the first word, capitalize the first
letter of each later word, join.

Pluralization:
- Most nouns: add `s`
- Ends in s, x, z, ch, sh: add `es`
- Ends in consonant + y: change y to `ies`
- Irregular: use standard English (Person → `people`, Child → `children`)

A relationship name must be unique within its record type and cannot match a field name on that
record type — which is why a USER field's relationship is `assignedToUser`, not `assignedTo`.

## Turning a TEXT Field Into an FK

When a normalization pass decides that a TEXT field is really a controlled vocabulary with its own reference table, the field is
**replaced**, not annotated: the TEXT field goes, an INTEGER field named for the reference table takes its
place, and a `MANY_TO_ONE` is added.

- Original field: `caseCategory` (TEXT)
- Reference table: `IRM Case Category`
- Replacement field: `caseCategoryId` (INTEGER), plus a `MANY_TO_ONE` named `caseCategory`

The FK field name comes from the **reference table's** name (camelCase + `Id`), not from the original TEXT
field's name, so the naming stays predictable when the two differ. If the reference table is left out of scope, the
field stays TEXT and there is no relationship.

Two consequences worth stating before you do this to a merged record type. **Removing a field from
`fields` deletes the column and its data** — see "Deletions and Other One-Way Changes" in `SKILL.md`. And the
relationship name (`caseCategory`) and the field name (`caseCategoryId`) differ by that `Id`, so an
expression reading the label has to go through the relationship
(`'recordType!IRM Case.relationships.caseCategory.fields.label'`), not the field.

## USER Field Relationships to SYSTEM_RECORD_TYPE_USER

USER fields store references to Appian authenticated users. This skill gives every USER field a
`MANY_TO_ONE` relationship to the platform's system user record type.

### Why Every USER Field Gets the Relationship

The USER field itself only stores the username. The relationship is what lets the record type
traverse to the user's record — first name, last name, email — in queries, grids, filters and record
views (e.g. `'recordType!IRM Case.relationships.assignedToUser.fields.firstName'`). Without it, those
user details are unreachable from the record type.

The user record type's fields, by name: `username`, `firstName`, `middleName`, `lastName`,
`displayName`, `firstAndLastName`, `email`, `active` (false for a deactivated account), `userTypeName`,
`supervisor`, `title`, `phoneOffice`, `phoneMobile`, `phoneHome`, `city`, `state`, `country`,
`locale`, `timeZone`, `created`, `lastLoginTimestamp`, `userLocked`, `isServiceAccount` and
`customField1` … `customField10`. So "an active user with this email" is a query on `email` and
`active` together, not a lookup by email alone.

Add it automatically for every USER field; don't ask. Tell the user it was added.

### When to Use USER Fields

**Use USER type for:**
- Appian authenticated users in the system
- Audit fields tracking who performed actions (`createdBy`, `modifiedBy`)
- Assignment and ownership (`assignedTo`), approval workflow (`approvedBy`, `requestedBy`), issue reporting (`reportedBy`)

**Do NOT use USER type for:**
- ❌ External users (customers, vendors) → TEXT field + separate entity
- ❌ Employees who aren't Appian users → an Employee entity
- ✅ Employees who ARE Appian users (they sign in to assess, approve or review) → an Employee entity
  **with a USER field for the account** (`account`). That field is what record-level security rules
  and `loggedInUser()` comparisons reach people through; an email held as Text reaches neither. See
  `security.md` "Design the data model so a rule can reach the people".
- ❌ Roles or groups → GROUP field type
- ❌ Don't create a custom USER or EMPLOYEE table to represent Appian users — use USER fields with the system relationship

### When People Are Named by Email

A username cannot be derived from an email. `touser(left(email, find("@", email) - 1))` is a guess.
An account `jsmith` whose email is `john.smith@example.com` breaks it, and the result is a User
value that resolves to nobody, with no error. Look the account up through the User record type,
by its `email` field:

```sail
if(
  a!isNullOrEmpty(ri!email),
  null,
  a!localVariables(
    local!matches: a!queryRecordType(
      recordType: 'recordType!User',
      fields: 'recordType!User.fields.username',
      filters: {
        a!queryFilter(field: 'recordType!User.fields.email', operator: "=", value: ri!email),
        a!queryFilter(field: 'recordType!User.fields.active', operator: "=", value: true)
      },
      pagingInfo: a!pagingInfo(startIndex: 1, batchSize: 2)
    ).data,
    /* one account or no answer: two accounts can share an email */
    if(count(local!matches) = 1, touser(local!matches[1]['recordType!User.fields.username']), null)
  )
)
```

For a list of emails, run one query with `operator: "in"` before the loop and pick each username
with `displayvalue(email, <rows' emails>, <rows' usernames>, null)`. Do the lookup once, where the
record is created or imported, and store the result in the record's USER field (`account`, above).
After that, every read goes through its `{fieldName}User` relationship.

### Field Naming

Name the field for the role or action; the USER type already says it is a user:
- ✅ `createdBy` (not `createdByUsername`, `createdByUser`)
- ✅ `modifiedBy` (not `modifiedByUsername`, `lastModifiedBy`)
- ✅ `assignedTo` (not `assignedToUser`, `assignee`)
- ✅ `approvedBy` (not `approver`, `approvedByUser`)
- ✅ `requestedBy`, `reportedBy` (not `requestedByUser`, `reportedByUser`)

### Relationship Parameters

For each USER field, add one `MANY_TO_ONE` item to the record type file's `relationships`:

- `relationshipName`: `{fieldName}User` — `createdBy` → `createdByUser`, `modifiedBy` → `modifiedByUser`, `assignedTo` → `assignedToUser`, `approvedBy` → `approvedByUser`
- `sourceRecordTypeField`: the USER field's **name** (`createdBy`) — the merge reads its uuid for you (`branch-basics.md`)
- `targetRecordTypeFieldUuid`: `SYSTEM_RECORD_TYPE_USER_FIELD_username`. There is **no** name form for this one: the sentinel is not a field in any file, so `targetRecordTypeField` has nothing to look it up in
- `targetRecordTypeUuid`: `SYSTEM_RECORD_TYPE_USER` — the form a checkout writes. `targetRecordType: User`
  means the same and is accepted too; leave whichever the file has
- `relationshipType`: `MANY_TO_ONE`

`SYSTEM_RECORD_TYPE_USER` (the system record type) and `SYSTEM_RECORD_TYPE_USER_FIELD_username` (its
key field) are the same in every environment. They are **literal string values**, not variables to
retrieve — use them exactly as shown.

In the file — three USER fields and their three relationships, all in `record-types/IRM_Issue.yaml`:

```yaml
fields:
  - fieldName: id
    fieldType: INTEGER
    isPrimaryKey: true
  - description: The IT reviewer who owns this issue
    displayName: Assigned To
    fieldName: assignedTo
    fieldType: USER
  - displayName: Submitted By
    fieldName: createdBy
    fieldType: USER
  - displayName: Last Modified By
    fieldName: modifiedBy
    fieldType: USER
relationships:
  - relationshipName: assignedToUser
    relationshipType: MANY_TO_ONE
    sourceRecordTypeField: assignedTo
    targetRecordTypeFieldUuid: SYSTEM_RECORD_TYPE_USER_FIELD_username
    targetRecordTypeUuid: SYSTEM_RECORD_TYPE_USER
  - relationshipName: createdByUser
    relationshipType: MANY_TO_ONE
    sourceRecordTypeField: createdBy
    targetRecordTypeFieldUuid: SYSTEM_RECORD_TYPE_USER_FIELD_username
    targetRecordTypeUuid: SYSTEM_RECORD_TYPE_USER
  - relationshipName: modifiedByUser
    relationshipType: MANY_TO_ONE
    sourceRecordTypeField: modifiedBy
    targetRecordTypeFieldUuid: SYSTEM_RECORD_TYPE_USER_FIELD_username
    targetRecordTypeUuid: SYSTEM_RECORD_TYPE_USER
```

Note the asymmetry, and that it is not a mistake: the **source** end uses the name form
(`sourceRecordTypeField`) because that is how a branch file names a field, while the **target** end uses
the uuid form (`targetRecordTypeFieldUuid`) because the sentinel *is* the uuid. There is no
`targetRecordTypeField: username` — no file holds the system user record type, so a name there has
nothing to resolve against.

### Execution Order

1. **After** the FK relationships to reference tables and entities (`statusId`, `priorityId`, `customerId`)
2. **Before** inserting any sample data, so the data can be traversed
3. **In the same edit** as the FK relationships where both are being added — one `relationships`
   section, one merge. The merge sequences the per-relationship writes and threads `versionId`
   through them

```
Ticket fields: id, title, statusId, priorityId, createdBy (USER), modifiedBy (USER), assignedTo (USER)

1. Ticket.statusId → Status.id (MANY_TO_ONE, status);       Status.id → Ticket.statusId (ONE_TO_MANY, tickets)
2. Ticket.priorityId → Priority.id (MANY_TO_ONE, priority); Priority.id → Ticket.priorityId (ONE_TO_MANY, tickets)
3. Ticket.createdBy → SYSTEM_RECORD_TYPE_USER (MANY_TO_ONE, createdByUser)
4. Ticket.modifiedBy → SYSTEM_RECORD_TYPE_USER (MANY_TO_ONE, modifiedByUser)
5. Ticket.assignedTo → SYSTEM_RECORD_TYPE_USER (MANY_TO_ONE, assignedToUser)
```

The order is about **merges**, not edits. Naming each end's field (`sourceRecordTypeField: createdBy`)
lets every relationship be written in the file before anything is merged; what still has to hold is
that a relationship cannot be *dispatched* until its target record type is merged.
`SYSTEM_RECORD_TYPE_USER` is always merged, so the USER relationships need no wait at all — only the
cross-entity FK relationships do, and a merge that cannot write one says so and leaves it in the file
for the next merge.

USER values in sample data must be real usernames from the environment — see `record-types.md`
"Sample Data".
