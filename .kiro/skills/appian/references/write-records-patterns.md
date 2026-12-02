# Write Records Patterns

Patterns for saving data from interfaces to record types: inline writes with `a!writeRecords()` vs
process-based updates with `a!startProcess()`.

**Contents:** [Decision Tree](#decision-tree-inline-vs-process) ·
[Building the write process](#building-the-write-process) ·
[Section 1: Inline writes](#section-1-inline-updates-with-awriterecords) ·
[Section 2: Process-based writes](#section-2-process-based-updates-with-astartprocess)

Record references below are written by name (`'recordType!Order.fields.id'`), which is the form a
branch file holds: a checkout writes them that way, and the merge sends the uuid form the server
stores. Never invent a uuid to write that form by hand; a reference that carries uuids keeps them
only where a name cannot say which object is meant (`branch-basics.md`). A record type name
containing a space is single-quoted in the expression, so in YAML the value cannot ride in a
single-quoted scalar — see the limits in `branch-basics.md`.

---

## Decision Tree: Inline vs Process

The first question is a **design** question about the write, not an inventory question about the
branch. Asking "does an Update process model exist?" first gets the wrong answer in a new
application every single time — nothing exists yet, so every write comes out inline, including the
ones that should have been a process. Decide what the write *is*, then find or build the object.

```
Need to save form data to a record?
│
├─ 1. Is this write ONLY a write?
│  │     Nothing else happens: no approval, no notification, no second record,
│  │     no integration, no audit event, no branch on the data.
│  │
│  ├─ YES → a!writeRecords() inline (Section 1)
│  │  - Good for: a status field on a grid row, an inline edit, a lookup-table
│  │    admin screen, a "mark as read" button
│  │
│  └─ NO → a process model whose start form IS the form, opened by a record
│          action (Section 2); a!startProcess() from a button only for a
│          one-click change with nothing to fill in
│     - Any of: approval or a task for a person, a notification or email,
│       writing more than one record type, a record event, an integration
│       call, a business rule that decides what to write, anything that has
│       to keep going after the user closes the form
│
└─ 2. Only now: does that process model exist?
   ├─ YES → point a!startProcess() at it (Section 2)
   └─ NO  → CREATE it (see "Building the write process", below), then point at it.
            Do not fall back to inline because the object is missing —
            that is choosing the architecture by what is already on disk.
```

**Why this is the order.** In real Appian applications a write that carries any workflow at all goes
through a process model with a Write Records node; writing straight from SAIL is the exception,
reserved for a write with nothing attached to it. The two are not "simple vs complex" so much as
"the write is the whole story" vs "the write is one step in a story" — and a form's Save button is
usually the second one.

**When you are asked to check what exists** (extending an application you did not write):
```
List process-models/ and read the names.
Look for names containing: "Update", "Modify", "Edit", "Save", "Create"
Example: "Update Order", "Modify Customer", "Edit Ticket"
Then grep those files for the record type's name to confirm it writes THIS record type.
```
Reuse beats building a second process that writes the same record type. But an absence here decides
nothing except whether you write the model yourself.

---

## Building the write process

Three nodes, and it is the shape most of a CRUD application is made of:

```
Start Node  →  Write Records  →  End Node
```

- The **process variables** are the parameters `a!startProcess()` will pass — the record
  itself, one variable of its record type, and whoever initiated it if the model needs to know.
- The **Write Records node** (`Write Records and Related Records`) takes a record constructor in its
  `Records` input, exactly the value `a!writeRecords()` would have taken, and writes the record
  event that `a!writeRecords()` cannot.
- Add the workflow *around* that node — a User Input Task for an approval, a Send Email node, a
  script task for a derived field — which is the reason you chose a process in the first place.

**This is testable locally, with no server and no password:**

```bash
appian-dev test -input recordId=1 -input status=Approved \
  process-models/ACME_UpdateIssue.yaml
```

Reaching the End node passes; running out of flow with no End node reached fails; a node this
runtime cannot execute yet comes back *not run*, which is coverage and not a defect in your model.
The rows the Write Records node writes are visible to the rest of that run — so a Query Records node
after it reads them — and stay in memory: the branch's `data/default/data.sqlite` is left as it was, so
running the model again is the same run again, and the run says how many rows it wrote. `-persist`
merges them into the file instead, which is what leaves the record there afterwards. Details:
`local-testing.md`.

So "a process is harder to test" is not a reason to write inline. It is not true of the shape above.

---

## Section 1: Inline Updates with a!writeRecords()

**Use when the write is the whole story** — nothing happens except the row changing:
- A single field, or a few fields, on one record type
- No approval, no task, no notification, no integration, no record event
- No branch on the data, and nothing that continues after the form closes

Not "use when no process model exists". That is an inventory answer to a design question, and in a
new application it is always the same answer.

### The Form Template

```sail
a!localVariables(
  /* Query the record and the status lookup — see query-record-type-patterns.md */
  local!order: a!queryRecordByIdentifier(
    recordType: 'recordType!Order',
    identifier: ri!orderId,
    fields: {
      'recordType!Order.fields.id',
      'recordType!Order.fields.customerName',
      'recordType!Order.fields.totalAmount',
      'recordType!Order.fields.statusId',
      'recordType!Order.fields.notes'
    }
  ),
  local!statuses: a!queryRecordType(
    recordType: 'recordType!Order Status',
    fields: {
      'recordType!Order Status.fields.id',
      'recordType!Order Status.fields.label'
    },
    filters: a!queryFilter(
      field: 'recordType!Order Status.fields.isActive',
      operator: "=",
      value: true
    ),
    pagingInfo: a!pagingInfo(
      startIndex: 1,
      batchSize: 100,
      sort: a!sortInfo(field: 'recordType!Order Status.fields.sortOrder', ascending: true)
    )
  ).data,

  /* The form edits ONE copy of the row; local!order stays as queried */
  local!edit: local!order,
  local!saveSuccess: false,
  local!saveError: null,

  a!formLayout(
    titleBar: "Edit Order",
    contents: {
      a!messageBanner(
        primaryText: "Order updated.",
        backgroundColor: "SUCCESS",
        highlightColor: "POSITIVE",
        announceBehavior: "DISPLAY_AND_ANNOUNCE",
        showWhen: local!saveSuccess
      ),
      a!messageBanner(
        primaryText: "The order was not saved.",
        secondaryText: local!saveError,
        backgroundColor: "ERROR",
        highlightColor: "NEGATIVE",
        announceBehavior: "DISPLAY_AND_ANNOUNCE",
        showWhen: a!isNotNullOrEmpty(local!saveError)
      ),
      a!sectionLayout(
        label: "Order Details",
        contents: {
          a!textField(
            label: "Customer Name",
            value: local!edit['recordType!Order.fields.customerName'],
            saveInto: local!edit['recordType!Order.fields.customerName'],
            required: true
          ),
          a!floatingPointField(
            label: "Total Amount",
            value: local!edit['recordType!Order.fields.totalAmount'],
            saveInto: local!edit['recordType!Order.fields.totalAmount'],
            required: true
          ),
          a!dropdownField(
            label: "Status",
            placeholder: "Select a status",
            choiceLabels: local!statuses['recordType!Order Status.fields.label'],
            choiceValues: local!statuses['recordType!Order Status.fields.id'],
            value: local!edit['recordType!Order.fields.statusId'],
            saveInto: local!edit['recordType!Order.fields.statusId'],
            required: true
          ),
          a!paragraphField(
            label: "Notes",
            value: local!edit['recordType!Order.fields.notes'],
            saveInto: local!edit['recordType!Order.fields.notes']
          )
        }
      )
    },
    buttons: a!buttonLayout(
      primaryButtons: a!buttonWidget(
        label: "Save",
        style: "SOLID",
        submit: true,
        saveInto: a!writeRecords(
          records: local!edit,  /* the queried id makes this an update */
          onSuccess: {
            a!save(local!saveSuccess, true),
            a!save(local!saveError, null)
          },
          onError: {
            a!save(local!saveSuccess, false),
            a!save(local!saveError, fv!error)
          }
        )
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
)
```

### How the write behaves

- **Edit one copy of the row, and write the copy.** Each field reads `value: local!edit[<field>]`
  and saves to `saveInto: local!edit[<field>]`. The other way, a local for each field
  (`local!customerName: local!order['recordType!Order.fields.customerName']`, then
  `'recordType!Order'('recordType!Order.fields.customerName': local!customerName, …)` at save),
  touches every field in three places. A field missed in the rebuild shows on the form and is never
  saved. A rule input of the record type (`ri!order`) is edited the same way.
- **The record constructor** (`'recordType!Order'(...)`) takes field references as keys. Include only the
  fields to change; omitted fields stay unchanged.
- **The primary key is required for an update.** For a record type with a single primary key, a record
  without it is an insert: a new row is created with a generated id, the existing record is left
  unchanged, and no error is raised.
- **`onSuccess` / `onError`.** `onSuccess` gets `fv!recordsUpdated` (the written records, including new
  ids) and nothing else; `fv!newRecords` does not exist and fails at save with "Unresolved reference(s):
  fv!newRecords". `onError` gets `fv!error`. Always handle `onError`, or the user never sees a failure.
- **`submit` and `validate`.** `a!writeRecords()` in `saveInto` runs when the button is clicked, and its
  `onSuccess`/`onError` run from the write itself, with or without `submit`. `submit: true` submits the
  form after the saves run; in a task or start form this completes the task or starts the process.
  `validate` defaults to `true` when `submit` is `true` (and `false` otherwise), so `validate: true`
  beside `submit: true` adds nothing.

### Creating a record

Omit the primary key (Appian generates it; don't send `id: 0`), set the audit fields yourself, and read
the new id from `fv!recordsUpdated`:

```sail
/* local!edit: 'recordType!Order'() — an empty record for the fields to save into */
a!writeRecords(
  records: a!update(
    local!edit,
    {
      'recordType!Order.fields.statusId',
      'recordType!Order.fields.createdBy',
      'recordType!Order.fields.createdAt'
    },
    {cons!PREFIX_ORDER_STATUS_PENDING_ID, loggedInUser(), now()}
  ),
  onSuccess: {
    a!save(local!newOrderId, fv!recordsUpdated[1]['recordType!Order.fields.id']),
    a!save(local!saveSuccess, true)
  },
  onError: a!save(local!saveError, fv!error)
)
```

### Writing several records in one save

`records` takes a list, so one `a!writeRecords()` applies a batch — a bulk status change, say — as one
smart service:

```sail
a!writeRecords(
  records: a!forEach(
    items: local!selectedOrderIds,
    expression: 'recordType!Order'(
      'recordType!Order.fields.id': fv!item,
      'recordType!Order.fields.statusId': cons!PREFIX_ORDER_STATUS_SHIPPED_ID
    )
  ),
  onSuccess: a!save(local!saveSuccess, true),
  onError: a!save(local!saveError, fv!error)
)
```

The upserts of one `a!writeRecords` call run in a single database transaction: if any record fails, the
whole write rolls back, nothing is saved, and `onError` runs. The list can also hold records of more than
one record type, but this skill writes those through a process (Section 2), and two writes are never two
smart services in one `saveInto` (below).

### ❌ Submit without saveInto

```sail
/* ❌ WRONG when the interface must write the record: submit: true with no saveInto
   validates and submits the form (a task or start form completes) but writes nothing.
   That is only right when the process writes the record from the form's outputs. */
a!buttonWidget(label: "Save", submit: true)

/* ✅ CORRECT */
a!buttonWidget(label: "Save", saveInto: a!writeRecords(...), submit: true)
```

### One smart service per click

**A click runs at most one smart service.** `a!writeRecords`, `a!deleteRecords` and `a!startProcess`
share a single slot per save. A second one in the same `saveInto`, in either order, fails the whole
click with:

```
Attempted to run a second smart service, but only one smart service can be run per expression evaluation.
```

This holds even when the first call failed or wrote nothing: it is the call that uses the slot, not its
success. An `a!save` beside the one smart service is fine. The local runtime enforces the same rule, so a
local click finds it.

When one click has to write more than one thing, pick by how the records relate:

- **A parent and its children:** write the parent once, with the children in its relationship field.
  One `a!writeRecords` writes the whole tree, and sets each child's key from its parent, including a key
  the database creates on insert.

  ```sail
  saveInto: a!writeRecords(
    records: 'recordType!Assessment'(
      'recordType!Assessment.fields.id': ri!assessmentId,
      'recordType!Assessment.fields.statusId': cons!PREFIX_ASSESSMENT_STATUS_SUBMITTED_ID,
      'recordType!Assessment.relationships.answers': local!answers
    ),
    onSuccess: a!save(local!saveSuccess, true),
    onError: a!save(local!saveError, fv!error)
  )
  ```

  This runs locally as well, nested to any depth. One difference: locally each level of the tree is
  written as its own batch, so a write that fails partway leaves the earlier levels written, where the
  site rolls the whole write back. Test a failure path on the site.
- **Anything else** (unrelated record types, a write and then an email, a write that must be
  all-or-nothing): put the work in a process model and start it once with `a!startProcess`.

Before handing the form over, click each submit button: drive the page with `sail` against the local
renderer (`local-testing.md`). A click runs the button's `saveInto` and so finds a second smart
service; `appian-dev check` and a render that clicks nothing cannot.

### What `a!writeRecords()` cannot do

Write record events (use the Write Records node in a process model), run business logic beyond
required-field validation, send notifications, start approval workflows, update related records with
conditional logic, or call integrations. For any of these, use `a!startProcess()` (Section 2).

---

## Section 2: Process-Based Updates with a!startProcess()

**The usual shape is not a button at all.** A form that changes a record is the start form of the process
that writes it, opened by a record action (`appian-workflow-patterns.md`): the form submits, the process
writes. `a!startProcess()` in a button's `saveInto`, below, is for a button on a page or a view that starts
a process with no form of its own — a one-click change. A button like that which also carries input fields
must validate them itself: `validate: true`.

**Use a process when the write is one step in something larger** — which is the common case for a form's Save
button in a real application:
- Approval, or any task assigned to a person
- Notifications or email
- More than one record type written, or related records
- A record event (`a!writeRecords()` cannot write one)
- An integration call, or a business rule that decides what gets written
- Anything that has to continue after the user closes the form

If the model does not exist yet, **write it** (see "Building the write process") rather than
downgrading the design to an inline write.

The form is the template in Section 1; only the Save button's `saveInto` changes:

```sail
a!buttonWidget(
  label: "Save",
  style: "SOLID",
  submit: true,
  saveInto: a!startProcess(
    processModel: cons!PREFIX_UPDATE_ORDER_PROCESS,
    processParameters: a!map(order: local!edit),  /* the record, not a parameter per field */
    onSuccess: a!save(local!saveSuccess, true),
    onError: a!save(local!saveError, "The update did not start.")  /* binds no fv!error */
  )
)
```

The model's parameter `order` is `type: recordType!Order`, and its Write Records node writes
`={pv!order}` (`process-models.md` *Complete Example*).

- **`processModel`**: reference the process model through a PROCESS_MODEL constant named
  `PREFIX_UPDATE_<RECORDTYPE>_PROCESS` or `PREFIX_MODIFY_<RECORDTYPE>_PROCESS`, whose `value` is the
  process model's uuid (`appian-dev uuid process-models/<file>.yaml`). It must be an Update or Modify process, not a Create process
  with a start form.
- **`onError` gets no `fv!error`** (only `a!writeRecords` and `a!deleteRecords` provide it); save a
  message of your own. `onSuccess` gets `fv!processInfo`.
- **`processParameters`**: the names must match the process model's parameter variable names; the
  process does the Write Records node.
- **A process with no parameters takes `a!map()` or no `processParameters` at all, never `{}`.** Braces
  with names inside are a dictionary, which the smart service accepts. Empty braces are an empty list,
  which it refuses, so the process does not start and the click runs `onError`.

### Finding the Right Process

1. List `process-models/` — every process model in the branch is one file there
2. Look for names containing: "Update", "Modify", "Edit", "Save"
3. Read the candidate's file: check its process variables (the record, or its ID and the fields to update) and that it writes this record type
4. Verify it's NOT a "Create" process with a start form (those are for new records)

**Example search:**
```
ls process-models/ | grep -iE 'update|modify|edit|save'
→ Update_Order.yaml, Update_Customer.yaml, Modify_Product.yaml
```

The process's uuid — what `a!startProcess()` needs — is the `uuid` field inside the file you chose.

### When the Update Process Doesn't Exist

**It is not a fallback.** You reached this section because the write carries workflow, and that fact
does not change when the object turns out to be missing:

```
The write needs a process, and no process writes this record type?
└─ Build it: Start → Write Records → End, plus the workflow that made it a process.
   - Process variables = the parameters a!startProcess() will pass
   - Records input = the same record constructor an inline write would have used
   - Run it locally before wiring the form to it:
       appian-dev test -input <pv>=<value> process-models/<file>.yaml
   - Then point a!startProcess() at its uuid
```

Downgrading to an inline write here leaves the approval, the notification or the second record type
unimplemented, and the form looks finished. If you genuinely cannot build the model — the runtime
refuses a node you need, or the workflow is not specified yet — say so and leave the button
unwired rather than shipping a write that silently does less than was asked for.
