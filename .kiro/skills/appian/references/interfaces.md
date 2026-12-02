# Interfaces

Which interface type to build (dashboard, summary view, form, record action form, wizard) and the
anti-patterns: `appian-workflow-patterns.md`. Dashboard, summary and form layout skeletons:
`ui-patterns.md`. This file covers writing the interface object.

Record references below use the name form a branch file holds (`'recordType!Case.fields.title'`); the
merge qualifies them with uuids (`sail.md` "Record Type References").

## Contents

- [The Object File](#the-object-file)
- [Naming Conventions](#naming-conventions)
- [Input Patterns](#input-patterns)
- [Create/Update Form](#createupdate-form)
- [Showing and Editing One Record](#showing-and-editing-one-record)
- [Field Type to Component Mapping](#field-type-to-component-mapping)
- [Operation Sequence](#operation-sequence)
- [Conventions](#conventions)
- [Common Pitfalls](#common-pitfalls)
- [Test Cases](#test-cases)

## The Object File

`interfaces/CM_CaseForm.yaml`:

```yaml
name: CM_CaseForm
description: Create and update form for Case records
inputs:
  - name: record
    type: recordType!Case
  - name: isUpdate
    type: Boolean
  - name: cancel
    type: Boolean
expression: |
  a!formLayout(
    titleBar: if(ri!isUpdate, "Edit Case", "New Case"),
    contents: {}
  )
```

The SAIL is a plain multi-line string in `expression` — no escaping, no separate file. `inputs` is what types the `ri!` bindings during validation, so a `ri!` the file doesn't declare is a validation error rather than a silent null.

## Naming Conventions

- **Prefix**: Application prefix + underscore (e.g., `CM_`)
- **Pattern**: `PREFIX_InterfacePurpose` in PascalCase, no spaces
- **Examples**:
  - `CM_Dashboard` — main application dashboard
  - `CM_CaseSummary` — summary view for a Case record
  - `CM_CaseForm` — create/update form for Cases
  - `CM_CaseActionReassign` — record action form
  - `CM_CaseGrid` — reusable grid component

## Input Patterns

### Standard Form Inputs

| Input | Type | Purpose |
|---|---|---|
| `record` | Record Type | The record data being created/edited |
| `isUpdate` | Boolean | `true` for edit, `false` for create |
| `cancel` | Boolean | Set by Cancel button for process flow control |

Each field saves straight into `ri!record[<field>]` (*Create/Update Form*), and the process writes
`pv!record`. An input per field (`ri!title`, `ri!priorityId`, …) means the record has to be
rebuilt from them before it can be written, and each field added later changes the form, the model
and the rebuild.

### Summary View Inputs

| Input | Type | Purpose |
|---|---|---|
| `record` | Record Type | The record to display |
| `identifier` | Integer | Record ID (alternative to full record) |

### Record Action Form Inputs

| Input | Type | Purpose |
|---|---|---|
| `record` | Record Type | The record being acted on |
| `cancel` | Boolean | Cancel flow control |

No `isUpdate` — record actions always operate on existing records.

### Dashboard Inputs

Usually none. Dashboards query their own data.

### Input Type References

For built-in types, use the friendly name: `Text`, `Number (Integer)`, `Number (Decimal)`, `Boolean`, `Date`, `Date and Time`, `Time`, `User`, `Group`, `Document`, `Folder`, `Encrypted Text`, `Map`

For a record type input, the key in the file is `type:` and its value is the record type **by
name**, as a checkout writes it:

```yaml
inputs:
  - name: issue
    type: recordType!Issue
```

The name is the record type's `name`, spaces and all, with no quotes. The merge sends the server's
own spelling, the record type's uuid in the datatype namespace,
`'{urn:com:appian:recordtype:datatype}c401275e-…'`, and a file keeps that spelling only where the
branch has two record types of the name, or none. There is no separate `typeReference` key on an
interface's input.

**A record type you have not merged yet works here too.** `check` and a local render read the name,
and the merge sends the uuid once the record type has one, merging it first when both are in the
same merge. You do not have to merge the record type before writing the interface that takes it.

## Create/Update Form

ONE form creates and updates a record; the process model passes `isUpdate: false` for the create action
and `true` for the update action.

```sail
a!formLayout(
  titleBar: if(ri!isUpdate, "Edit Case", "New Case"),  /* a!formLayout has no label parameter; label: is silently dropped */
  contents: {
    a!sectionLayout(
      label: "Case Details",
      contents: {
        a!textField(
          label: "Title",
          value: ri!record['recordType!Case.fields.title'],
          saveInto: ri!record['recordType!Case.fields.title'],
          required: true
        ),
        a!dropdownField(
          label: "Priority",
          placeholder: "Select a priority",
          data: a!recordData(
            recordType: 'recordType!Priority',
            filters: a!queryFilter(field: 'recordType!Priority.fields.isActive', operator: "=", value: true)
          ),
          choiceLabels: 'recordType!Priority.fields.label',
          choiceValues: 'recordType!Priority.fields.id',
          value: ri!record['recordType!Case.fields.priorityId'],
          saveInto: ri!record['recordType!Case.fields.priorityId'],
          required: true
        ),
        a!pickerFieldUsers(
          label: "Assigned To",
          maxSelections: 1,
          value: ri!record['recordType!Case.fields.assignedTo'],
          saveInto: ri!record['recordType!Case.fields.assignedTo']
        )
      }
    )
  },
  buttons: a!buttonLayout(
    primaryButtons: a!buttonWidget(
      label: if(ri!isUpdate, "Save Changes", "Create Case"),
      style: "SOLID",
      submit: true
    ),
    secondaryButtons: a!buttonWidget(
      label: "Cancel",
      style: "OUTLINE",
      value: true,
      saveInto: ri!cancel,
      submit: true,
      validate: false
    )
  )
)
```

- **The primary key is never an input.** It is generated on create; show it, if at all, as display text
  in update mode. Fields such as the created date are read-only in update mode.
- `submit: true` closes the form and returns control to the process model. Validation runs before submit
  by default; Cancel sets `validate: false` — with validation on, empty required fields would block
  cancelling.
- Cancel saves `true` into `ri!cancel` so the process model can skip the record write.
- The primary button carries the action ("Create Case", "Save Changes"), not "Submit".
- Button styles are only `"SOLID"`, `"OUTLINE"`, `"GHOST"`, `"LINK"` — `components/button-instructions.md`.
- Choices for a lookup field come from its record type, never a hard-coded list — `dropdown-patterns.md`.
- A form that writes records itself (no process) instead of submitting: `write-records-patterns.md`.

## Showing and Editing One Record

Show the record in a **read-only summary view** built from display components — headings, rich text, tags,
card layouts — and let a **record action** open the create/update form above with `isUpdate: true`. Do not
show values in input fields set to `readOnly` or `disabled`: they look editable, still validate, and cost
performance.

```sail
a!localVariables(
  local!case: a!queryRecordByIdentifier(
    recordType: 'recordType!Case',
    identifier: ri!identifier,
    fields: {
      'recordType!Case.fields.title',
      'recordType!Case.fields.createdAt',
      'recordType!Case.relationships.status.fields.label',
      'recordType!Case.relationships.priority.fields.label',
      'recordType!Case.relationships.assignedToUser.fields.firstName',
      'recordType!Case.relationships.assignedToUser.fields.lastName'
    }
  ),
  a!headerContentLayout(
    header: a!cardLayout(
      contents: {
        a!headingField(text: local!case['recordType!Case.fields.title'], size: "LARGE", headingTag: "H1"),
        a!tagField(
          label: "Status",
          labelPosition: "COLLAPSED",
          tags: a!tagItem(
            text: a!defaultValue(local!case['recordType!Case.relationships.status.fields.label'], "N/A"),
            backgroundColor: "ACCENT"
          )
        )
      }
    ),
    contents: {
      a!sectionLayout(
        label: "Details",
        contents: {
          a!richTextDisplayField(
            label: "Priority",
            labelPosition: "ADJACENT",
            value: a!defaultValue(local!case['recordType!Case.relationships.priority.fields.label'], "N/A")
          ),
          a!richTextDisplayField(
            label: "Assigned To",
            labelPosition: "ADJACENT",
            value: if(
              a!isNullOrEmpty(local!case['recordType!Case.relationships.assignedToUser.fields.firstName']),
              "N/A",
              local!case['recordType!Case.relationships.assignedToUser.fields.firstName'] & " " &
                local!case['recordType!Case.relationships.assignedToUser.fields.lastName']
            )
          ),
          a!richTextDisplayField(
            label: "Created",
            labelPosition: "ADJACENT",
            value: if(
              a!isNullOrEmpty(local!case['recordType!Case.fields.createdAt']),
              "N/A",
              text(local!case['recordType!Case.fields.createdAt'], "MMM d, yyyy h:mm a")
            )
          )
        }
      )
    }
  )
)
```

- The "Edit Case" record action is usually a `relatedActionShortcutKeys` entry on the record view (no SAIL);
  placement options: `appian-workflow-patterns.md` "Surfacing Record Actions on Interfaces".
- Show lookup values through the relationship's `label`, a USER field's name through its `{fieldName}User`
  relationship, and `"N/A"` for an empty value.
- Related child records go in grids below the details — `ui-patterns.md` "Summary View Pattern".

### Alternative: edit in place

Only when the user must edit in place, use ONE component per field and toggle it — don't swap display and
input components with `if()`:

```sail
/* local!isEditing: false; local!edit: local!case — ONE editable copy of the row, not a local per field */
a!textField(
  label: "Title",
  value: local!edit['recordType!Case.fields.title'],
  saveInto: local!edit['recordType!Case.fields.title'],
  readOnly: not(local!isEditing)
),
a!buttonLayout(
  primaryButtons: {
    a!buttonWidget(label: "Edit", style: "SOLID", saveInto: a!save(local!isEditing, true), showWhen: not(local!isEditing)),
    a!buttonWidget(
      label: "Save",
      style: "SOLID",
      saveInto: { a!writeRecords(...), a!save(local!isEditing, false) },
      showWhen: local!isEditing
    )
  },
  secondaryButtons: a!buttonWidget(
    label: "Cancel",
    style: "OUTLINE",
    /* put the copy back to the record as queried */
    saveInto: { a!save(local!edit, local!case), a!save(local!isEditing, false) },
    showWhen: local!isEditing
  )
)
```

Toggle `a!dropdownField` and `a!checkboxField` with `disabled: not(local!isEditing)` — they have no
`readOnly`.

The `a!writeRecords(...)` is a placeholder for whichever write path applies, not a recommendation. If
the save carries anything besides the write — an approval, a notification, a second record type, a
record event, an integration — it belongs in a process model and the button calls `a!startProcess()`;
build the model if it does not exist yet rather than writing inline because it is missing. Inline is
right when the write is the whole story. See `write-records-patterns.md`.

## Field Type to Component Mapping

| Field type | Input (form) | Display (summary view) |
|---|---|---|
| **TEXT** | `a!textField`, or `a!paragraphField` with `characterLimit: 255` — a TEXT column holds 255 characters, so a longer entry fails at save | The value in `a!richTextDisplayField` |
| **EXTRA_LONG_TEXT** | `a!paragraphField` — the field for anything a person may write more than 255 characters into | The value in `a!richTextDisplayField` |
| **INTEGER** | `a!integerField` | `tostring()` |
| **DECIMAL** | `a!floatingPointField` | `fixed()` or `dollar()` |
| **BOOLEAN** | `a!checkboxField` (no `readOnly` — use `disabled`) | `if(x, "Yes", "No")` — the raw value shows "true"/"false" |
| **DATE** | `a!dateField` | `text(date, "MMM d, yyyy")` |
| **DATETIME** | `a!dateTimeField` | `text(datetime, "MMM d, yyyy h:mm a")` → "Jul 1, 2026 8:34 AM" in the viewer's time zone. Unformatted, it shows the viewer's locale default with the zone: "7/1/2026 8:34 AM EDT" |
| **TIME** | No time input component exists; use `a!textField` | `text(time, "h:mm a")`, or `a!timeDisplayField` |
| **USER** | `a!pickerFieldUsers` with `maxSelections: 1` | The name through the `{fieldName}User` relationship (`firstName`, `lastName`), or `user(x, "firstName") & " " & user(x, "lastName")` |
| **Lookup FK** (`priorityId`, `statusId`) | `a!dropdownField` querying the lookup record type (no `readOnly` — use `disabled`); `dropdown-patterns.md` | The related `label` (`'recordType!Case.relationships.priority.fields.label'`) |

**USER fields:** never collect a username in an `a!textField`.

❌ `a!textField(label: "Assigned To (username)", value: local!assignedTo, saveInto: local!assignedTo, helpTooltip: "Enter username")`

✅ `a!pickerFieldUsers(label: "Assigned To", value: local!assignedTo, saveInto: local!assignedTo, maxSelections: 1)`

The picker validates that the user exists, offers type-ahead search, shows the full name and prevents
typos. A User value shown as text — in a text field or rich text — is the raw username ("john.smith"); a
read-only `a!pickerFieldUsers` shows the display name ("John Smith") with an avatar, so in the edit-in-place
pattern the same picker serves both modes.

## Operation Sequence

**Creating with inputs and expression:**
1. `new_object kind=interface name="..."` (or `appian-dev new interface <name>`) → gives you
   `interfaces/<name>.yaml`
2. Write the SAIL into the file, with no leading `=`:
   - `expression` — the SAIL
   - `inputs` — the interface parameters; the expression references them via `ri!` by name
3. `appian-dev check` — fix the file at any line it reports (`validation-checkpoint.md`)
4. Render the page and look at it — the local renderer runs the file as it stands
   (`local-testing.md`). Go back to step 2 as many times as it takes
5. `merge_branch`

**Updating an existing interface:**
1. Read `interfaces/<name>.yaml` to see current state
2. Edit `expression` or `inputs` in place
3. `appian-dev check`, fix what it reports, and render the page
4. `merge_branch`

`check` catches YAML, field and reference errors — and a misspelled function name, against the palette the checkout cached — while the change is still a local file. It does not catch a **type mismatch**, and it cannot tell you the page works: a clean check over an interface that renders an empty grid is the normal case. Rendering it with `sail` is what answers that (`local-testing.md`).

**Renaming an input is a breaking change.** Every `ri!` reference to the old name breaks — in this expression, and in any other object that calls this interface with that parameter. Grep the branch for the old name before merging.

## Conventions

- One interface per purpose (don't combine unrelated views)
- Create separate interfaces for: dashboard, each summary view, each form, each record action
- Forms with Cancel need the cancel button to save `true` into `ri!cancel`
- Required fields before optional within sections
- Group fields by business meaning, not by data type

## Common Pitfalls

- **An `ri!` the file's `inputs` don't declare** — `check` reports it; add the input alongside the expression
- **Mismatched `ri!` names** — expression references must exactly match input names
- **Wrong top-level layout** — `a!formLayout()` for forms, `a!headerContentLayout()` for dashboards/summaries
- **Plain-text record type names sent to the server** — the stored form is `'recordType!{uuid}Name.fields.{fieldUuid}fieldName'`. In a branch file you may write `recordType!Name.fields.fieldName` and the merge qualifies it (`references/expressions.md`); a name with a space still needs the single quotes
- **Forgetting Cancel button on forms** — process model forms need Cancel to save into `ri!cancel`
- **Overloading a single interface** — keep dashboard, summary, and form separate
- **Treating a file upload's value as one document** — `a!fileUploadField` saves a **List of Document**
  even with `maxSelections: 1` and one file uploaded. `document(local!file, "extension")`, a record field of
  type Document and a single-document rule input all refuse it: "The passed parameter(s) are of the wrong
  type. Received the type List of Document." Take the one document with `index(local!file, 1, null)` where a
  single one is wanted, and keep the variable a list for the upload's own `value` and `saveInto`

## Test Cases

Test cases save a set of input values against an interface so it can be re-rendered with those inputs and checked for rendering errors. Interface test cases always use NO_ERRORS assertion mode — they pass if the interface renders cleanly, fail if it throws a runtime error.

**They are part of the interface's file** — a `test-cases:` list in `interfaces/<name>.yaml`, which a
checkout brings back and a merge writes back. So write them as an ordinary edit, alongside the
expression, and run them with `appian-dev test interfaces/<name>.yaml`. Cover each meaningful input
combination: the modes or states the interface can be in, and the null cases.

```yaml
test-cases:
  - name: Read-only mode
    assertionType: NO_ERRORS
    inputs:
      - name: readOnly
        value: "true"
      - name: application
        value: ""
```

### Flow

1. Write the cases into the interface's file, alongside the expression
2. `appian-dev test interfaces/<name>.yaml` — offline
3. If any fail, fix the expression or the case inputs, then re-run
4. Merge

**NO_ERRORS is a low bar, and worth knowing the shape of.** A case passes when nothing throws, so an
interface that renders an empty grid, a `-1` count, or a component with no data passes every case it
has. That is what `sail` is for (`local-testing.md`): the cases catch a regression that breaks
rendering, and driving the page catches one that merely makes it wrong.
