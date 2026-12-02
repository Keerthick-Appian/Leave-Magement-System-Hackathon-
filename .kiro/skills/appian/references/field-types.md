# Record Type Field Types

The `fieldType` of an item in a record type file's `fields` section is one of thirteen values. Use the exact string — these are case-sensitive, and a value outside the list is a shape error naming the whole enum. Only eleven of them make a database-backed field: TEXT, EXTRA_LONG_TEXT, NUMBER, INTEGER, DECIMAL, DATE, DATETIME, BOOLEAN, USER, GROUP, DOCUMENT. TIME is accepted only for custom (expression-backed) fields, because the database column layer has no time-of-day type; FOLDER is in the enum but is not a record field type.

**`fieldName` is camelCase**, always — the database column is the UPPER_SNAKE_CASE one and it is derived, not written here. (Across 4,216 fields in twelve checked out applications: 3,603 camelCase, 592 a single lowercase word, 21 with an underscore.)

## Field Type Reference

### TEXT

String value for names, descriptions, codes, and free-text content.

- **Constraints**: none you can set from the file. Column length is not part of a record type's read shape, so there is nowhere to put it and `length:` on a field is a shape error. The column gets the platform default, Appian's Text type, which stores up to 255 characters; set an explicit length in Appian Designer. Long Text stores up to 4,000 characters and truncates longer values in Appian. For longer content use EXTRA_LONG_TEXT.
- **When to use**: Names, titles, codes, short descriptions — text that fits in 255 characters. Use for short codes and display names such as a reference table's `label`.
- **Not for what a form lets someone write at length.** A comment, a reason or a note behind an `a!paragraphField` whose `characterLimit` is above 255 — or that sets none — saves into a 255-character column, and the 256th character fails the save after the form accepted it. Make the field EXTRA_LONG_TEXT (below), or hold the form to `characterLimit: 255`. Decide when the record type is designed: the type is set when the field is created.
- **Naming**: camelCase, no special prefix. A reference table's display field is `label` (see `data-modeling.md` "Reference Tables").
- **Example**:
  ```yaml
  - fieldName: caseTitle
    fieldType: TEXT
  ```

### NUMBER

Numeric value that can hold both integers and decimals. A general-purpose numeric type.

- **Constraints**: None specific. Stores both whole numbers and decimals.
- **When to use**: When you need a numeric field that may hold either integers or decimals, or when the precision requirements are not strict. Prefer INTEGER or DECIMAL when the data type is known.
- **Example**: `fieldName: "score", fieldType: "NUMBER"`

### INTEGER

Whole number value without decimals.

- **Constraints**: None specific. No decimal component.
- **When to use**: Primary keys (with `isPrimaryKey: true`), foreign keys, counts, quantities, and any whole-number value. This skill uses a single INTEGER primary key on every record type (a convention — Appian also allows Text keys and composite keys; `check` requires exactly one `isPrimaryKey` field on a record type that creates its table).
- **Naming**:
  - Record type field: Primary keys = `id` (house convention), Foreign keys = `[referencedEntity]Id` (camelCase, e.g., `statusId`)
  - Database column: Primary keys = `ID`, Foreign keys = `[REFERENCED_TABLE]_ID` (UPPER_SNAKE_CASE, e.g., `STATUS_ID`)
- **Example**: `fieldName: "id", fieldType: "INTEGER", isPrimaryKey: true`
- **Example FK**: `fieldName: "statusId", fieldType: "INTEGER"` → Database column: `STATUS_ID`

### DECIMAL

Numeric value with decimal precision.

- **Constraints**: None specific. Stores fractional values.
- **When to use**: Currency amounts, percentages, measurements, ratings, and any value requiring decimal precision.
- **Example**: `fieldName: "totalAmount", fieldType: "DECIMAL"`

### DATE

Date value without a time component (year-month-day).

- **Constraints**: None specific. Stores date only.
- **When to use**: Birthdays, due dates, effective dates, and any date where time of day is not relevant.
- **Naming**: end in `Date` (e.g., `dueDate`, `effectiveDate`, `birthDate`) — never `On`.
- **Example**: `fieldName: "dueDate", fieldType: "DATE"`

### DATETIME

Date and time value with timestamp precision.

- **Constraints**: None specific. Stores both date and time.
- **When to use**: Audit timestamps (`createdAt`, `modifiedAt`), event timestamps, and any value where both date and time matter.
- **Naming**: end in `At` (e.g., `createdAt`, `closedAt`).
- **Example**: `fieldName: "createdAt", fieldType: "DATETIME"`

### TIME

Not available as a database-backed field type — the server rejects it. Use DATETIME for a moment in time, or TEXT for a free-form time string. A custom (expression-backed) field, `isCustomField: true`, may be declared TIME.

### BOOLEAN

True/false value.

- **Constraints**: None specific. Stores true or false.
- **When to use**: Flags, toggles, binary states. Use for universal binary concepts (active/inactive, enabled/disabled). For domain-specific binary pairs (approved/rejected), consider a reference table instead.
- **Naming**: `is` prefix, camelCase (e.g., `isActive`, `isArchived`, `isPrimary`).
- **Example**: `fieldName: "isActive", fieldType: "BOOLEAN"`

### USER

Reference to an Appian user.

- **Constraints**: None specific. Stores an Appian username.
- **When to use**: Assigned users, created-by/modified-by audit fields, and any field that references an Appian platform user. Never create a separate record type to represent users — use USER fields that reference Appian's built-in user system.
- **Naming**:
  - Record type field: camelCase with context (e.g., `assignedTo`, `createdBy`, `modifiedBy`)
  - Database column: UPPER_SNAKE_CASE (e.g., `ASSIGNED_TO`, `CREATED_BY`, `MODIFIED_BY`)
  - Do NOT use `Username` suffix on record type fields
- **Standard audit fields**: `createdBy`, `modifiedBy` (NOT `createdByUsername`, `modifiedByUsername`)
- **Relationship**: each USER field gets a MANY_TO_ONE to `SYSTEM_RECORD_TYPE_USER` named `{fieldName}User` — see `relationship-patterns.md` "USER Field Relationships to SYSTEM_RECORD_TYPE_USER"
- **Example**: `fieldName: "createdBy", fieldType: "USER"` → Database column: `CREATED_BY`

### GROUP

Reference to an Appian group.

- **Constraints**: None specific. Stores an Appian group identifier.
- **When to use**: When a record needs to reference an Appian security group — for example, assigning ownership to a team or department group.
- **Example**: `fieldName: "owningGroup", fieldType: "GROUP"`

### DOCUMENT

Reference to an Appian document.

- **Constraints**: None specific. Stores a reference to an uploaded document.
- **When to use**: File attachments, uploaded documents. For a single document per record, add a DOCUMENT field directly. For multiple documents per record, create a separate child record type with a DOCUMENT field and a one-to-many relationship from the parent.
- **Example**: `fieldName: "attachment", fieldType: "DOCUMENT"`

### EXTRA_LONG_TEXT

Text field for content longer than Long Text allows, stored in a large-text column.

- **Constraints**: None you can set. Stores up to 64,000 characters; longer values do not sync into the record type. A record type can have at most three Extra Long Text fields, and these fields can only be used in certain places in an application. On read it is recognized by the field's XL text subtype rather than by a length, which is why TEXT and EXTRA_LONG_TEXT are separate types here instead of one type with a size.
- **When to use**: Free text a person may write more than 255 characters of — comments, reasons, detailed descriptions, notes — since a TEXT field created from a file holds 255. There are three per record type, so give them to the longest fields and hold the rest of the form to 255. A record grid cannot query one (`check` reports it as `recordFieldExtraLongText`): show it in a summary view or a form, not as a grid column. Use TEXT for everything else.
- **Example**: `fieldName: "detailedNotes", fieldType: "EXTRA_LONG_TEXT"`

## Field Configuration Properties

Each item in the `fields` section of `record-types/<Name>.yaml` supports these properties:

| Property | Type | Required | Default | Description |
|---|---|---|---|---|
| `fieldName` | string | yes | — | The field name, in **camelCase**. It is not the database column: the column is derived in UPPER_SNAKE_CASE (`statusId` → `STATUS_ID`) |
| `fieldType` | string | yes | — | One of the 13 values above (11 for a database-backed field) |
| `isPrimaryKey` | boolean | no | false | Set on exactly one field — `check` requires it when the record type creates its table |
| `isUnique` | boolean | no | false | Enforces uniqueness constraint on the column |
| `displayName` | string | no | — | Human-readable label for the field |
| `description` | string | no | — | Description of the field's purpose |
| `uuid` | string | after merge | — | The server mints it. Omit it on a field you are adding — its presence is what says "this field already exists" |
| `isCustomField` | boolean | no | false | `true` for an expression-backed field; it also routes the merge to a different endpoint. Read-only once set |
| `expression`, `calculationType` | string | custom only | — | The custom field's expression and `REAL_TIME`/`SYNC_TIME` |
| `sourceFieldType` | string | read-only | — | The concrete column type the database reports (`VARCHAR(255)`) |

There is no `length`, and no `updateTable`: both exist in the servlet's field request but not in what a record type read returns, so neither has a place in the file.
