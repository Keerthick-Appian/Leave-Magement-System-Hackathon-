# Building an Application from a Spec

How to build a whole application in a branch, in the order that works, with one verified example of
every object kind. Read this file whole, once, before the first write. It replaces reading
`record-types.md`, `interfaces.md`, `process-models.md`, `sites.md` and `local-testing.md` piece by
piece: each section below says which reference to open for a case it does not cover, and you should
only need those for the unusual.

Every file in this document passed `appian-dev check` together, in one branch, as written.

## In one screen

1. **Plan the objects before writing any**: the record types and their relationships, the groups
   (one per role), the rules, the interfaces, the process models, the site's pages. One prefix for
   everything (`ACME`). Write the plan into `DECISIONS.md` with the choices the spec leaves open.
2. **Write in batches, not one object per turn.** One command writes a whole layer — every record
   type, or every interface of an area — as files, with quoted heredocs (below). Then one
   `appian-dev new -adopt <paths>` registers them all and checks them, printing `check`'s findings
   (or `N objects valid.`) and exiting 1 on an error. A batch of fifteen files is one write and one
   adopt: two turns, not forty-five. After fixing a finding, run the same `new -adopt` again.
3. **Build in this order**, so each layer's references already exist: groups and constants → record
   types → expression rules → interfaces → process models → record views and actions → site.
4. **Secure the data, not the pages**: row security on every record type the spec restricts, and a
   permission re-check in every process that writes (*Security*). The pages' visibility is not enough.
5. **Test an area once it is built**, not each object as you write it: `check` the batch, `test` the
   rules and processes that carry logic, prove each restricted persona cannot open what they must not,
   then drive each persona through the pages with `sail`.
6. **Merge at milestones** — the data layer early, then each finished area — not to see whether a file
   is accepted: `check` says what the site refuses.

Build it in one agent. An application of this size — a hundred or so objects — is not faster with
subagents (bench rounds 6 and 7: the same wall time, more cost), because each one re-reads the spec
and this skill. `parallel-build.md` is for applications several times larger. The one exception is
the scenario walk at the end, which goes to fresh subagents (*Walk the scenarios in fresh
subagents*, below).

## Writing files

**A quoted heredoc writes a file exactly as typed** — `<<'EOF'`, with the quotes, interpolates
nothing, so SAIL's `{…}`, `"…"`, `$` and `\` arrive intact. Several files in one command:

```bash
mkdir -p groups constants
cat > groups/ACME_Reviewers.yaml <<'EOF'
name: ACME Reviewers
description: People who review cases.
EOF
cat > constants/ACME_REVIEWER_GROUP.yaml <<'EOF'
name: ACME_REVIEWER_GROUP
description: The reviewers group.
type: GROUP
value: ACME Reviewers
EOF
appian-dev new -adopt groups/ACME_Reviewers.yaml constants/ACME_REVIEWER_GROUP.yaml   # registers, then checks
```

- **Write the file, then `new -adopt` it**, and do not run `check` after it: `new -adopt` has already
  checked the files it was given, in check's format and with check's exit code. Adoption registers the
  object as a draft — a `local-…` id the branch records against the path, not in the file — and adds a
  process model's `errorAlertGroupUuid`.
  Write no `appUuid` or `parentFolderUuid`: a draft naming neither is created in the branch's
  application and that application's folder for its kind (a document names its own folder, and a
  folder's file keeps its parent, which adoption and `fmt` write in). Do not run
  `appian-dev new` first and then overwrite the skeleton — there is nothing in it to keep. The same
  `new -adopt` call is safe after every batch: a file already recorded is counted and left alone.
- **A draft's file needs no `uuid:` line.** `check`, `status`, the merge and the local runtime (`test`,
  `eval`, a served page) read which draft a file is from the branch's records, by its path. Moving or
  renaming a draft's file by hand is refused until it is moved back.
- **An expression is always a block**: `expression: |-` with the expression indented below it. A plain
  YAML value cannot hold `: `, and every keyword argument has one.
- **Change files in one batch that fails loudly.** Several replacements across several files, then
  `check` on those files, is one call — and each turn re-reads the whole conversation, so batching is
  cheaper than one Edit per change. But a plain `s.replace(old, new)` does nothing when `old` is not
  there, and `sed -i` mangles SAIL's quotes and braces. Use this form, which writes nothing unless every
  old text is found exactly once:

```bash
python3 - <<'PY' && appian-dev check interfaces/ACME_CaseForm.yaml expression-rules/ACME_OpenCases.yaml
import pathlib, sys
EDITS = [  # (file, old text, new text); r'''…''' takes SAIL's quotes, braces and backslashes as typed
    ("interfaces/ACME_CaseForm.yaml",
     r'''label: "Title"''',
     r'''label: "Case title"'''),
    ("expression-rules/ACME_OpenCases.yaml",
     r'''value: 1''',
     r'''value: cons!ACME_STATUS_OPEN_ID'''),
]
text = {}
for path, old, new in EDITS:
    s = text.get(path) or pathlib.Path(path).read_text()
    if s.count(old) != 1:
        sys.exit(f"{path}: the old text occurs {s.count(old)} times, not once; nothing was written:\n{old}")
    text[path] = s.replace(old, new)
for path, s in text.items():
    pathlib.Path(path).write_text(s)
PY
```

  Make each old text long enough to be unique — a whole line, not a word. Never build SAIL with a Python
  f-string (`{…}` is its placeholder syntax), and don't use `sed -i` on SAIL. To change most of a small
  file, rewrite it whole with a heredoc instead.
- **A generator is for genuinely repetitive files** — twenty interfaces that differ in one entity —
  and nothing else. A hand-written heredoc is shorter than the script that writes it.
- **Never regenerate an object that has merged** — a record type above all, or any other kind. A
  generator writes a create; once the object exists, its file is the checkout's, and a rewrite drops
  what the site keeps and re-sends what only a create takes (a record type's `createTable`), which
  `check` refuses. Edit the file in place; `appian-dev revert <file>` puts the merged version back if an
  edit went wrong.
- **Fix a parse error first.** One record type that does not parse makes every reference to it an error
  in every file that names it; the first finding in the file is the real one.

### Pointing at another object

Most references are by **name**, and the merge resolves them: `rule!ACME_CanReview`,
`cons!ACME_REVIEWER_GROUP`, `'recordType!ACME Case.fields.title'`, a relationship's
`targetRecordType: ACME Case`, a security rule's `fields: [createdBy]`. A few keys take an **id**
instead — a site page's `targetUuid`, a form's `interfaceUuid`, a record action's
`processModelUuid`, a GROUPS security rule's `groupUuids`. Write those objects after their targets
are adopted, and take the ids from `appian-dev uuid` in an UNquoted heredoc (these files hold no SAIL
that a `$` could break):

```bash
id() { appian-dev uuid "$1" 2>/dev/null | awk '{print $NF}'; }
PM=$(id "ACME Create Case"); FORM=$(id ACME_CaseForm)
```

A draft's id is its `local-…` id until its first merge, and that is what the reference holds; the
merge rewrites it.

### Looking up a function

`appian-dev functions <name …>` prints each function's signature as this branch's site declares it,
one line each, required parameters starred; `-v` adds every parameter's type and description, and
`-search <word>` finds functions by what they do. An interface component (`a!buttonWidget`,
`a!gridField`, …) is a system rule, for which the site gives parameter names only — no types or
descriptions — so for what a component's parameter does, read its documentation page. A name the site does not offer is refused with the
nearest ones. Read it before writing a call you are unsure of; a wrong parameter costs a check.

## Groups and constants

A group per role, and a `GROUP` constant for each, so expressions never name a group by string:

```yaml
# groups/ACME_Reviewers.yaml
name: ACME Reviewers
description: People who review cases.
```

```yaml
# constants/ACME_REVIEWER_GROUP.yaml — a GROUP constant's value is the group's NAME
name: ACME_REVIEWER_GROUP
description: The reviewers group.
type: GROUP
value: ACME Reviewers
```

```yaml
# constants/ACME_STATUS_OPEN_ID.yaml — the id of a row of the status table (Record types, below)
name: ACME_STATUS_OPEN_ID
description: The id of the Open row of ACME Case Status.
type: INTEGER
value: 1
```

`ACME_STATUS_CLOSED_ID` (`2`) is the same.

A constant's `type` is upper case: `TEXT`, `INTEGER` (−2147483647 to 2147483647), `NUMBER`, `BOOLEAN`
(value `1` or `0`), `DATE`, `DATETIME` (`2026-03-14 09:30:00`, no `T`), `GROUP`, `USER`,
`PROCESS_MODEL`, `RECORD_TYPE`, and the rest in `supporting-objects.md`. Membership is tested with
`a!isUserMemberOfGroup(loggedInUser(), cons!ACME_REVIEWER_GROUP)`, never a group name in a string.

## Record types

A database-backed record type that creates its own table:

```yaml
# record-types/ACME_Case.yaml
name: ACME Case
pluralName: Cases
description: A case raised for review.
sourceType: DATABASE
createTable: true
dataSourceName: jdbc/Appian
tableName: ACME_CASE
fields:
  - fieldName: id
    fieldType: INTEGER
    isPrimaryKey: true
  - fieldName: title
    fieldType: TEXT
  - fieldName: statusId
    fieldType: INTEGER
  - fieldName: details
    fieldType: EXTRA_LONG_TEXT
  - fieldName: createdBy
    fieldType: USER
  - fieldName: createdAt
    fieldType: DATETIME
relationships:
  - relationshipName: status
    relationshipType: MANY_TO_ONE
    sourceRecordTypeField: statusId
    targetRecordType: ACME Case Status
    targetRecordTypeField: id
```

```yaml
# record-types/ACME_Case_Status.yaml — the value set, one row per status
name: ACME Case Status
pluralName: Case Statuses
description: The statuses a case can be in.
sourceType: DATABASE
createTable: true
dataSourceName: jdbc/Appian
tableName: ACME_CASE_STATUS
fields:
  - fieldName: id
    fieldType: INTEGER
    isPrimaryKey: true
  - fieldName: label
    fieldType: TEXT
  - fieldName: sortOrder
    fieldType: INTEGER
  - fieldName: isActive
    fieldType: BOOLEAN
```

```yaml
# record-types/ACME_Case_Note.yaml — many notes to one case
name: ACME Case Note
pluralName: Case Notes
description: A note on a case.
sourceType: DATABASE
createTable: true
dataSourceName: jdbc/Appian
tableName: ACME_CASE_NOTE
fields:
  - fieldName: id
    fieldType: INTEGER
    isPrimaryKey: true
  - fieldName: caseId
    fieldType: INTEGER
  - fieldName: note
    fieldType: TEXT
relationships:
  - relationshipName: case
    relationshipType: MANY_TO_ONE
    sourceRecordTypeField: caseId
    targetRecordType: ACME Case
    targetRecordTypeField: id
```

- `fieldName` is camelCase; the column is derived. Field types: `TEXT`, `EXTRA_LONG_TEXT`, `INTEGER`,
  `DECIMAL`, `NUMBER`, `DATE`, `DATETIME`, `BOOLEAN`, `USER`, `GROUP`, `DOCUMENT`.
- **A TEXT column holds 255 characters.** A field a form lets someone write more into — a comment, a
  reason, a description — is `EXTRA_LONG_TEXT` (at most three per record type, and a record grid
  cannot query one, so show it in a summary view or a form — or see `branch-and-cli.md` →
  `recordFieldExtraLongText` for a grid column), or the form holds it to `characterLimit: 255`.
- A relationship names both ends by name: `sourceRecordTypeField` is this record type's field, and
  `targetRecordType`/`targetRecordTypeField` the other's. Relationships go on the many side; the one
  side can add the `ONE_TO_MANY` back-reference if it walks to its children.
- **A status, priority or category is a table like `ACME Case Status`**, in a small application too: an
  integer `statusId`, a relationship, a constant per id. Expressions compare `statusId` to the constant
  and show `'recordType!ACME Case.relationships.status.fields.label'`. A new status is then a row, and a
  rename is one label (`data-modeling.md` *Status and Other Managed Value Sets*).
- `relationship-patterns.md` for USER-field relationships to the system User record type,
  `data-modeling.md` for lookup tables and audit fields, `field-types.md` for each type.

### Views, actions, row security and user filters

Added to the record type once the interfaces and process models they name exist — `processModelUuid`
and `groupUuids` are ids (see *Pointing at another object*):

**A change to a record is a record action**: a `RELATED_ACTION` (or a `LIST_ACTION` to create one) whose
process model's start form is the form, opened in a dialog. The summary view stays read-only and shows the
action as a shortcut (`relatedActionShortcutKeys`); the form validates by submitting. A button on a view or
a page that writes or starts a process itself is for a one-click change with nothing to fill in — "Mark as
read" — not for a form.

```yaml
views:
  - urlStub: summary
    nameExpr: '"Summary"'
    uiExpr: |-
      rule!ACME_CaseSummary(case: rv!record)
    launchType: DIALOG
actions:
  - key: createCase
    displayName: New Case
    actionType: LIST_ACTION
    processModelUuid: local-rembc4dqflg6        # $(id "ACME Create Case")
    icon: f067
securityRules:
  - membershipType: GROUPS                       # reviewers see every case
    groupUuids: [local-lrpqa3uy7qih]             # $(id "ACME Reviewers")
    isActive: true
    conditionOperator: AND
  - membershipType: FIELDS                       # and anyone sees the cases they created
    fields: [createdBy]
    isActive: true
    conditionOperator: AND
user-filters:
  - name: Status
    facetType: LIST_OF_VALUES
    sourceField: statusId
    labelExpression: '"Status"'
    useRelatedRecordValues: true
    relatedRecordDisplayFieldName: status.label
    relatedRecordSort: ASCENDING
```

- **The first view is the summary view**, and a record type needs one before anything links to it:
  `a!recordLink` to a record type with no view is refused by `check` and by the site.
- A `LIST_ACTION` appears on the record list (create); a `RELATED_ACTION` on a record, with
  `contextExpr: '{case: rv!record}'` handing the record to the process model's parameter and a
  `visibilityExpr` saying who sees it.
- **Row security**: each rule admits users, and a user sees a row any rule admits. `FIELDS` admits the
  users a USER field holds (dot through relationships: `case.createdBy`); `GROUPS` admits a group's
  members. When the spec restricts a record type it is required, not optional — see *Security* below.
- A `LIST_OF_VALUES` filter offers the options it lists (`options:`, the default matched by label) or,
  as here, the related table's rows. A grid of your own shows it only by its `name`:
  `userFilters: 'recordType!ACME Case.filters.Status'` (*Interfaces*). `record-type-user-filters.md` for
  listed options and date filters.

## Security: who may see and change each record

**Page visibility, a dashboard's filter and a button's `showWhen` are not security.** Anyone in the
application's users group can open any record by its address and query any record type they can view,
whatever the pages show them. When the spec restricts records — "a manager sees only their reports'
assessments", "access by relationship, not only by what dashboards list" — the restriction belongs on the
DATA, and graders check it there: every Appian build in the bench lost marks for enforcing it only in the
interfaces. For each record type the spec restricts:

1. **Row security that mirrors the spec's relationship rules** (*Views, actions, row security* above):
   `FIELDS` rules over USER fields, `GROUPS` for roles that see everything, `RELATED_RECORDS` through a
   relationship. Where people are linked by email rather than by a User field, a `securityExpression`
   instead — a record type takes one form or the other, never both:

   ```yaml
   securityExpression: |-
     =a!queryFilter(
       field: 'recordType!ACME Ticket.fields.ownerEmail',
       operator: "=",
       value: lower(user(loggedInUser(), "email"))
     )
   ```

   Either form is enforced locally as on the site, for the user a run names. A record type with no row
   security is visible row for row to everyone who can view it — right for a lookup table, wrong for
   anything personal.
2. **Every write goes through a process that re-checks.** A form's gate is only the UI: the process it
   starts can be started by anyone holding the initiator role, with any record. So the process tests the
   same rule the UI tests, in a gateway before its Write Records node, as the user who started it:

   ```yaml
     - id: 1
       type: core.4
       name: Allowed?
       coordinates: [308, 112]
       connections:
         - targetNodeId: 2          # the write path
           activityChained: true
         - targetNodeId: 4          # the end, writing nothing
           activityChained: true
       decision:
         conditions:
           - expression: |-
               =rule!ACME_CanCloseCase(user: pp!initiator, case: pv!case)
             targetNodeId: 2
             label: Allowed
         defaultPath: 4
   ```

   A permission rule takes the user as an input (`ACME_CanCloseCase(user, case)`) so the UI can call it with
   `loggedInUser()` and the process with `pp!initiator`. Give a process's `initiator` role to the roles that
   may start it (`security.yaml` → an `objects` entry for the model; `security.md`); where a relationship
   rather than a role decides, keep the role broad and let the gateway decide. Do not write restricted data
   with `a!writeRecords` from a button: it runs as whoever clicks, with no second check.
3. **The users group is Viewer on record types, never Editor**: editing a record type's design is not
   using the application.
4. **A record view is kept from a user by row security**, not by its interface. A check inside the summary
   view only shapes what an admitted user sees; it does not stop the record being opened.

**Who may open, start and see what is `security.yaml`**, at the branch root — never a block in an object's
file. A default per kind, and an entry per object whose map differs, groups by name. A role an entry leaves
out holds nobody, and each kind has its own role names (`security.md` has the table):

```yaml
defaults:
  record-types:
    roles:
      - {roleName: administrator, groups: [ACME Administrators]}
      - {roleName: viewer, groups: [ACME Users]}         # rows are then narrowed by row security
  process-models:
    roles:
      - {roleName: administrator, groups: [ACME Administrators]}
      - {roleName: initiator, groups: [ACME Users]}
  sites:
    roles:
      - {roleName: viewer, groups: [ACME Users]}
  groups:
    roles:
      - {roleName: administrator, groups: [ACME Administrators]}   # a group has no viewer role
objects:
  process-models/ACME_Close_Case.yaml:
    roles:
      - {roleName: administrator, groups: [ACME Administrators]}
      - {roleName: initiator, groups: [ACME Reviewers]}
```

Changing a kind's default reaches every object of it, so the merge asks for `-with-security-defaults`
(`withSecurityDefaults`) and names what it would change.

**Prove it as a persona who must not see.** As each restricted persona, ask for a record they must not
see, by its id, the way an address would:

```bash
appian-dev eval -q -user tom.alvarez "a!queryRecordType(recordType: 'recordType!ACME Ticket', \
  filters: a!queryFilter(field: 'recordType!ACME Ticket.fields.id', operator: \"=\", value: 1), \
  pagingInfo: a!pagingInfo(1, 1), fetchTotalCount: true).totalCount"     # 0: hidden from Tom
```

or `appian-dev test -q -user tom.alvarez -row 1 record-types/ACME_Ticket.yaml`, which says whether the row
is hidden from him and what hid it — the rules or the security expression. Then
`appian-dev test -q -user tom.alvarez process-models/ACME_Close_Case.yaml -input …` to see the process refuse
him: it ends without reaching the write.

## Expression rules

```yaml
# expression-rules/ACME_CanReview.yaml
name: ACME_CanReview
description: True when the signed-in user is a reviewer.
inputs: []
expression: =a!isUserMemberOfGroup(loggedInUser(), cons!ACME_REVIEWER_GROUP)
test-cases:
  - name: as anyone
    assertionType: NO_ERRORS
```

- An input is `{name, type}`; types are the designer's names: `Text`, `Number (Integer)`,
  `Number (Decimal)`, `Boolean`, `Date`, `Date and Time`, `User`, `recordType!ACME Case`, and
  `multiple: true` for a list.
- Quote a test case's `name` when it reads as a number or boolean (`name: "2027"`); YAML would make it one.
- A test case's input `value` is an **expression**: text is `'"Open"'`, a number `'42'`, a record
  `"='recordType!ACME Case'('recordType!ACME Case.fields.title': \"x\")"`. A bare word is a name, and
  `check` refuses it. `EXPECTED_OUTPUT` with `expectedOutput` asserts a value; `NO_ERRORS` only that
  it evaluates. The default case's inputs are what the site evaluates the rule with when it saves it.
- **Write the default test case with the rule or interface, not after.** Without one, the save evaluates
  it with every input a typed null and refuses it if that errors — `queryFilter value must not be
  null`, `identifier cannot be null`, `Invalid types`. Give each object that takes an id, a record or a
  filter value a default case with a real value, and guard a filter that may legitimately be empty with
  `applyWhen: a!isNotNullOrEmpty(ri!status)`. `check` reports the same refusal as `[evaluation:on-save]`;
  fixing them one round trip at a time cost a bench run 25 checks. One that names groups it evaluated
  with **no members** is the site before your memberships are pushed: make the expression hold for an
  empty group — pushing memberships first does not change what the save sees. **An interface with rule
  inputs can't be created at all without a test case**: the site refuses it ("Interface has no test
  inputs saved as Default"), and the merge sends the file's default case with the create to satisfy it.
- A query rule: `a!queryRecordType(recordType: 'recordType!ACME Case', filters: a!queryFilter(field:
  'recordType!ACME Case.fields.statusId', operator: "=", value: ri!statusId), pagingInfo: a!pagingInfo(1, 50)).data`.
  `query-record-type-patterns.md` for aggregation, relationships and sorting.
- **Pass the record, not a map of its fields**: `rule!ACME_CanCloseCase(user: …, case: pv!case)`, never
  `case: a!map(title: …, status: …)` — a misspelt map key reads null unreported, a misspelt field is a
  `check` error. A rule that changes a field returns the record:
  `a!update(ri!case, 'recordType!ACME Case.fields.statusId', cons!ACME_STATUS_CLOSED_ID)` (a field
  reference, not a name). `expressions.md` *Inputs*.
- **A page is not the table.** `batchSize` is at most 5,000, and `pagingInfo(1, -1)` is refused. Logic
  that must see every row — an import's check for existing rows, a dedupe, a delete, a total — pages
  through the table or aggregates in the query (`query-record-type-patterns.md` → *A page is not the
  table*). Replacing `-1` with `5000` passes on sample data and drops every row past the 5,000th.

## Interfaces

A form, a summary view and a list page — the three shapes most applications are made of:

```yaml
# interfaces/ACME_CaseForm.yaml — a create form, the start form of ACME Create Case
name: ACME_CaseForm
description: Create a case.
inputs:
  - name: case
    type: recordType!ACME Case
  - name: cancel
    type: Boolean
expression: |-
  =a!formLayout(
    titleBar: "New Case",
    contents: {
      a!textField(
        label: "Title",
        value: ri!case['recordType!ACME Case.fields.title'],
        saveInto: ri!case['recordType!ACME Case.fields.title'],
        required: true,
        characterLimit: 255
      ),
      a!paragraphField(
        label: "Details",
        value: ri!case['recordType!ACME Case.fields.details'],
        saveInto: ri!case['recordType!ACME Case.fields.details']
      )
    },
    buttons: a!buttonLayout(
      primaryButtons: a!buttonWidget(
        label: "Create",
        submit: true,
        validate: true,
        style: "SOLID",
        saveInto: {
          a!save(ri!case['recordType!ACME Case.fields.statusId'], cons!ACME_STATUS_OPEN_ID),
          a!save(ri!case['recordType!ACME Case.fields.createdBy'], loggedInUser()),
          a!save(ri!case['recordType!ACME Case.fields.createdAt'], now())
        }
      ),
      secondaryButtons: a!buttonWidget(
        label: "Cancel",
        value: true,
        saveInto: ri!cancel,
        submit: true,
        validate: false,
        style: "OUTLINE"
      )
    )
  )
```

**Every field edits one copy of the record** — `ri!case[<field>]` here, and the process writes
`pv!case` whole. An update form is the same form, handed the record by its related action
(`contextExpr: '{case: rv!record}'`); one that queries its own row edits `local!edit: local!case` and
writes `local!edit`. Never a local or a rule input per field (`local!title: ri!case[…title]`) rebuilt
into `'recordType!ACME Case'(…)` at save: a field missed in the rebuild shows and is never saved.
`write-records-patterns.md` *How the write behaves*.

A button checks the form's `required` fields and validations when it validates: `submit: true` does by
default, and any other button only with `validate: true`. Give `validate: true` to a wizard's Next — moving
to the next step removes this step's fields, so they are checked now or never — and to any other button
that saves the form's input without submitting. `validationGroup` narrows WHICH fields a validating button
checks (the same group on the fields and the button), and does nothing on a button that does not validate.

A component goes only where its parent's parameter takes that kind: `a!buttonArrayLayout(buttons:)` and
`a!buttonLayout` take `a!buttonWidget`s, and an `a!recordActionField` given to one is dropped without a
word, locally and on the site. Put a record action in an `a!recordActionField` of its own.

```yaml
# interfaces/ACME_CaseSummary.yaml — the record type's summary view
name: ACME_CaseSummary
description: A case's summary view.
inputs:
  - name: case
    type: recordType!ACME Case
expression: |-
  =a!sectionLayout(
    label: ri!case['recordType!ACME Case.fields.title'],
    contents: {
      a!richTextDisplayField(
        label: "Status",
        value: a!richTextItem(text: ri!case['recordType!ACME Case.relationships.status.fields.label'], style: "STRONG")
      ),
      a!paragraphField(label: "Details", readOnly: true, value: ri!case['recordType!ACME Case.fields.details'])
    }
  )
```

```yaml
# interfaces/ACME_CaseList.yaml — a site page: every case, with the create action
name: ACME_CaseList
description: Every case, for the site's home page.
inputs: []
expression: |-
  =a!gridField(
    label: "Cases",
    data: 'recordType!ACME Case',
    columns: {
      a!gridColumn(
        label: "Title",
        sortField: 'recordType!ACME Case.fields.title',
        value: a!linkField(links: a!recordLink(label: fv!row['recordType!ACME Case.fields.title'],
          recordType: 'recordType!ACME Case', identifier: fv!identifier))
      ),
      a!gridColumn(
        label: "Status",
        sortField: 'recordType!ACME Case.relationships.status.fields.sortOrder',
        value: fv!row['recordType!ACME Case.relationships.status.fields.label']
      )
    },
    userFilters: 'recordType!ACME Case.filters.Status',  /* the filter's name; {…} for several */
    recordActions: a!recordActionItem(action: 'recordType!ACME Case.actions.createCase')
  )
```

- A field reference is `'recordType!ACME Case.fields.title'`, quoted; a relationship walks as
  `'recordType!ACME Case Note.relationships.case.fields.title'`.
- **A form's buttons submit**: `submit: true` ends the task; `validate: true` enforces `required` and
  `validations`, and `validate: false` on Cancel skips them. A button's `saveInto` runs before submit.
- A grid over a record type pages, sorts and filters itself; `fv!row` is the row, `fv!identifier` its
  key. A `paragraphField` over a TEXT field needs `characterLimit: 255` (see *Record types*).
  `userFilters` shows the record type's user filters above the grid, by name; a misspelt one is a
  `check` error.
- **A related record's field is a path on `fv!row`** (the Status column), fetched with the row — never a
  rule or query per row. A count per row is one query grouped by the foreign key, before the loop
  (`query-record-type-patterns.md` *Counts Per Item*). `check` warns on both per-row shapes.
- Write a component where it is used, not into an `a!localVariables` local: a component held in a local
  loses its saves on the site.
- Colors: `"ACCENT"`, `"POSITIVE"`, `"NEGATIVE"`, `"SECONDARY"` or a hex; not `"WARN"` on rich text.
  `component-reference.md` has every component's parameters; `ui-patterns.md` the layouts that read
  well (dashboards, KPI cards, wizards).

## Process models

A start form, a gateway and a write — the create flow behind the record list action:

```yaml
# process-models/ACME_Create_Case.yaml
name: ACME Create Case
description: Creates a case from the submitted form.
processVariables:
  - name: case
    type: recordType!ACME Case
    isParameter: true
  - name: cancel
    type: Boolean
    isParameter: true
startForm:
  en_US:
    interfaceUuid: local-dj5ghc4pmnrm             # $(id ACME_CaseForm)
    inputMap:
      case: case
      cancel: cancel
nodes:
  - id: 0
    type: core.0
    name: Start
    coordinates: [112, 112]
    connections:
      - targetNodeId: 1
        activityChained: true
  - id: 1
    type: core.4
    name: Cancelled?
    coordinates: [308, 112]
    connections:
      - targetNodeId: 2
        activityChained: true
      - targetNodeId: 3
        activityChained: true
    decision:
      conditions:
        - expression: =pv!cancel
          targetNodeId: 3
          label: Cancelled
      defaultPath: 2
  - id: 2
    type: internal3.write_records_to_source_23r3
    name: Write Case
    coordinates: [504, 112]
    connections:
      - targetNodeId: 3
        activityChained: true
    assignment:
      attended: false
    data:
      inputs:
        - name: Records
          expression: ={pv!case}
      outputs:
        - name: RecordsUpdated
          saveInto: pv!case
  - id: 3
    type: core.1
    name: End
    coordinates: [700, 112]
    connections: []
```

**Data that is legitimately empty gets its path BEFORE the node**: a write of an empty list ("Records
must not be null or empty"), a lookup that finds nothing, an optional selection left empty. Route it with
a gateway (`=a!isNullOrEmpty(…)`) to a branch that skips the write or ends cleanly.

**A write that fails on good data needs a route too.** By default a failed Write Records or Delete
Records node pauses the whole process (`PauseOnError` absent means on), and whatever status it set
half-way stays: a "Processing" record that never finishes. Turn the pause off, catch the node's own
outputs, and branch on them. Verified on a 26.7 site: a text value too long for its column took this
route, and so did an empty `Records` list.

```yaml
  - id: 2
    type: internal3.write_records_to_source_23r3
    name: Write Items
    coordinates: [504, 112]
    connections:
      - targetNodeId: 3
        activityChained: true
    assignment:
      attended: false
    data:
      inputs:
        - name: Records
          expression: =pv!items
        - name: PauseOnError
          value: 0                                # a literal, never an expression
      outputs:
        - name: ErrorOccurred
          saveInto: pv!writeFailed                # Boolean pv
        - name: Error
          saveInto: pv!writeError                 # Text pv: the platform's message
  - id: 3
    type: core.4
    name: Write failed?
    coordinates: [700, 112]
    connections:
      - targetNodeId: 4
        activityChained: true
      - targetNodeId: 5
        activityChained: true
    decision:
      conditions:
        - expression: =a!defaultValue(pv!writeFailed, false)
          targetNodeId: 4                         # Mark Failed → Tell Support → End
          label: Failed
      defaultPath: 5                              # carry on
```

The Failed branch is two nodes: **Mark Failed** writes the status "Failed" and `pv!writeError`, and
**Tell Support** — a Send E-Mail to the application's support or administrators group (or a task
assigned to it) — says which record failed and quotes `pv!writeError`. A status flag alone is read by
nobody: the process completed, so the model's error alerts never fire, and the record sits at "Failed"
until someone happens to open it.

- Do this for **every** write and delete that comes after the process has set an "in progress" status
  — not just the first: one unrouted write later in the chain leaves the record stuck in "in progress"
  with nobody told. Put the gateway straight after each node: the next write's outputs replace the pvs.
- Saving `ErrorOccurred` into a pv that no gateway reads is the same as not saving it. `appian-dev lint`
  reports both (`unreadErrorOutput`). If a failure really may be ignored, leave `PauseOnError` on instead,
  and the failure pauses the process and alerts its error group.
- With the pause off, the run ends COMPLETED whether or not the write failed. So a test that passes
  because the run completed proves nothing: read back the status row it wrote.
- An exception flow is a timer's, not an error's. It does not catch a failed node.
- **Three ways to run the Failed branch locally.** Each gives the node the same outputs, locally and on
  the site:
  - an input that leaves `Records` empty;
  - a text value past its column's length. A field this branch created is checked at the length its
    save will create: 255 characters for Text. A field checked out from the site is checked at its own
    length. NOT NULL is not checked;
  - a mock that fails the node, for failures the store can't produce (a deadlock, a lost connection). In
    the world's `smart-service-mocks.yaml`, `error:` is an expression, and its text becomes the node's
    `Error` output:

    ```yaml
    answers:
      - service: internal3.write_records_to_source_23r3
        error: '"Deadlock found when trying to get lock"'
    ```

    Nothing is written. Add `match:`, keyed by the node's inputs, to fail only some calls. A Write Records
    entry can only fail the node, since the runtime does the write itself.

  Then `test -persist` and read the Failed row back.

A task assigned to a group, then a script task and a write — the review flow:

```yaml
# process-models/ACME_Review_Case.yaml (nodes only; variables as above, `cancel` not a parameter)
  - id: 1
    type: internal.17                             # User Input Task
    name: Review Case
    coordinates: [308, 112]
    connections:
      - targetNodeId: 2
        activityChained: true
    assignment:
      attended: true
      assignTo: =cons!ACME_REVIEWER_GROUP
    data:
      customInputs:                               # the task's own variables, each bound to a pv
        - name: case
          type: recordType!ACME Case
          expression: =pv!case
          saveInto: pv!case
        - name: cancel
          type: Boolean
          expression: =pv!cancel
          saveInto: pv!cancel
    forms:
      en_US:
        interfaceUuid: local-dj5ghc4pmnrm         # $(id ACME_CaseForm)
        inputMap:
          case: case
          cancel: cancel
  - id: 2
    type: internal.16                             # Script Task
    name: Close Case
    coordinates: [504, 112]
    connections:
      - targetNodeId: 3
        activityChained: true
    assignment:
      attended: false
    data:
      customOutputs:                              # no `name`; never `data.outputs` on a script task
        - expression: =cons!ACME_STATUS_CLOSED_ID
          saveInto: pv!case['recordType!ACME Case.fields.statusId']
```

- Every node has `id`, `type`, `name`, `coordinates`; every connection `targetNodeId` and
  `activityChained`; an end node's `connections` is `[]`. A gateway's every condition target needs a
  connection, and `defaultPath` names the other.
- `expression: =pv!x` is evaluated; `value:` is a literal.
- **These examples chain every connection because each ends at what the user sees next.** Chain only
  that far. Work the user does not wait for — an import, a bulk write or delete, notifications — goes
  after an unchained connection, or into a model started by a Start Process with `IsSynchronous: 0`
  (not a synchronous Sub-Process): otherwise the user sits at the submitted form until it all ends.
  `process-models.md` → *`connections`* has the rule and what `test` does with the child.
- A node type's inputs and outputs: `appian-dev env -describe <type>` (`internal3.sendemail3`,
  `internal3.write_records_to_source_23r3`). Send E-Mail, timers, subprocesses and Start Process are
  in `process-models.md` → *Node Configuration Patterns*.
- **People the spec names by email**: Send E-Mail's `To` takes the address itself. Where a User is
  needed — a task's assignee, a USER field, row security — look the account up by email through the
  User record type — `a!queryRecordType(recordType: 'recordType!User', fields:
  'recordType!User.fields.username', filters: a!queryFilter(field: 'recordType!User.fields.email',
  operator: "=", value: …), …)`, in full in `relationship-patterns.md` *When People Are Named by Email*
  — and store the User once. Never cut a username out of the address: an account whose username
  differs resolves to nobody, unreported.
- **Once a model has merged, edit its checked out file** rather than writing it again from scratch:
  a written file is a create's shape, and `check` refuses its create-only keys on an update. The same
  holds for every kind (*Writing files*).

## Sites

```yaml
# sites/ACME_Cases.yaml
name: ACME Cases
displayName: Cases
webAddressIdentifier: acme-cases
pages:
  - name: Cases
    type: INTERFACE
    targetUuid: local-t43x4sifhfkv                # $(id ACME_CaseList)
    webAddressIdentifier: cases
```

A page's title is `name` (static) or `titleExpr` (an expression), one of the two; `visibilityExpr`
hides it from those it is false for (`=a!isUserMemberOfGroup(loggedInUser(), cons!ACME_REVIEWER_GROUP)`).
A page interface takes no inputs. `sites.md` for page groups, record-list pages and branding.

## Sample data

A record type's rows can be a CSV beside the branch's data, read by every local evaluation ahead of the
database: `data/default/rows/<record type uuid>.csv` (`appian-dev uuid record-types/ACME_Case.yaml`),
with the **field** names as its header:

```csv
id,title,statusId,details,createdBy,createdAt
1,Printer jammed,1,,dana.whitfield,2026-03-14 09:30:00
```

The status table's rows go in its own file (`1,Open,1,true`), with the ids the constants hold. A Boolean
is `true`/`false`, a Date `2026-03-14`. The people a USER field names are the branch's directory:
`appian-dev users` lists them, `users -add <username>` adds one and `users -add-to "<group>"
<username>` puts them in a group. Where the spec gives people as emails, take each username from the
User record type by email (*Process models* above), never from the address. `local-testing.md` →
*Seeding rows without a server* for the rest.

## Test an area once it is built

```bash
appian-dev check -user dana.whitfield record-types interfaces expression-rules process-models sites
appian-dev test -q -user dana.whitfield expression-rules        # every stored case
appian-dev test -q -user dana.whitfield process-models          # every model's stored cases
appian-dev test -q -user dana.whitfield -adhoc interfaces/ACME_CaseList.yaml
```

- `check` is offline, cheap and says what the site refuses on save; run it over the batch you wrote,
  not after each file. An unchanged set of `not checked` lines is printed once and summarised after.
- **Test a process model with stored cases, not ad hoc runs and sqlite read-backs.** Write
  `data/process-params/<model file>.yaml` once, with a case per path the spec names; every later
  `appian-dev test` re-runs it from the pristine rows:

```yaml
# data/process-params/ACME_Close_Case.yaml
scenarios:
  - name: owner closes
    user: tom.alvarez
    parameters:
      case: |-
        =index(a!queryRecordType(recordType: 'recordType!ACME Case',
          pagingInfo: a!pagingInfo(1, 1)).data, 1, null)
    tasks:                                   # the confirmation task, answered
      - task: Confirm Close
        answers: {confirmed: true}
    reaches: [Closed]
    writes:
      - recordType: ACME Case
        fields: {statusId: 2}
        count: 1
    deletes:                                 # rows removed, as writes: claims rows written
      - recordType: ACME Case Hold
        fields: {caseId: 7}
    emails:
      - to: dana.whitfield@example.com
        body: /suite/sites/acme-cases/page/cases/   # a deep link, not the site root
  - name: a stranger is refused
    user: marcus.hale
    parameters: {case: '=null'}
    reaches: [Not Allowed]
    writes:
      - recordType: ACME Case
        count: 0
```

  That case is for a user the role map LETS start the model and its gateway turns away. A user the
  role map refuses is a scenario of `name:`, `user:` and `refused: true` alone — it passes exactly when
  the start is refused. **Never delete a failing case to make a count pass**: fix the model, or correct
  the case's claim and say why in DECISIONS.md.
  `test -h process-models` has every key. A node that fails with `PauseOnError: 0` fails the case
  unless `failedNodes:` names it. `-input` (a literal, or `=expression`) runs a model once ad hoc while
  you explore; `-save-case <name>` on a run that came out right appends it as a case to edit.
- **Sweep the site as every persona in one call** before driving anything:

```bash
appian-dev test -all -user dana.whitfield,marcus.hale,tom.alvarez sites/ACME_Cases.yaml
```

  Per persona and page: rendered, hidden (and by which expression), or the error — and for a rendered
  page the record actions, buttons and links on it, and record actions withheld from that persona.
  Without `-all` it lists only what did not render. It reads each page as a person opening it; it does
  not click.
- **Drive with `sail` only what the sweep cannot show** — a click, a form's submit and its validation,
  a dialog. The account is part of the address:

```bash
S=$(jq -r .baseUrl ~/.appian/appian-dev-endpoint.json); S=${S%/}
export SAIL_HOME=/tmp/sail-dana
sail login "$S/api/branches/<Branch>/live/as/dana.whitfield"   # read its answer: never >/dev/null
sail load acme-cases cases                  # the site's and the page's webAddressIdentifier
sail interact acme-cases "New Case"         # a button or a record action
sail show acme-cases                        # re-read without a request
```

  Read what the page lists, check it against the spec's scenario, and move on; `local-testing.md` has
  value formats, dialogs and `checkpoint`/`restore` for undoing what a session wrote. One `SAIL_HOME`
  per persona keeps their sessions apart.
- **Read the whole answer.** Do not `grep` a command's output down to the lines you hope for
  (`| grep completed`): an error or a 500 is then the line you filtered out, and nothing repeats it.
  `-q` makes `test` short; `check` is short already (it has no `-q`).

### Walk the scenarios in fresh subagents

By the time every page exists, this conversation is several hundred thousand tokens long, and each
call re-reads all of it. Walking the scenarios takes fifty or more calls of `sail` and `test` that
need none of it — in the bench they were a third of a run's cost. So once every page renders (merged,
or locally when the run ends before a merge) and the sweep below is clean, hand the walk (steps 3 and 4 of *Before you call it done*) to
**fresh subagents**: new ones with their own brief, not forks, which would inherit this whole context.
**Split the scenarios between two or three walkers** — by persona, or by group of scenarios — and
**start them all in one message**, with any auditor, so **each finishes within about five minutes**.
A walker started only when another has reported adds its whole run to the wait. Where the harness has
no subagents, walk them yourself.

Each brief carries everything its walker needs, because it has read nothing:

- the branch directory, and that it **must not edit, adopt or merge anything**: it tests and reports;
- its share of the scenarios by id, and which section of `SPEC.md` holds them, so it reads those and not the whole
  spec; the persona each scenario names and that persona's account;
- the site's and its pages' web addresses, and the `sail` session setup above (one `SAIL_HOME` per
  persona under its own scratch directory, `checkpoint`/`restore` around writes);
- to read `references/local-testing.md` and nothing else of the skill;
- what to return: for each scenario, pass or fail, and for each failure the step, what it saw, the
  spec line it contradicts, and the exact command that shows it — in under forty lines. Ask for
  **failures against the spec only, not opinions**: a fix made on the walker's taste can break a
  requirement.

- **Do not walk any scenario yourself**, before the hand-off or beside it. In this context each call costs
  several times what it costs the walker, and the walker repeats it anyway.
- **Keep this context warm while they walk: its cache lasts five minutes.** A turn that resumes within
  five minutes of the last one re-reads this context from cache, which is cheap; one that resumes later
  re-writes all of it — about a dollar at this size, in every bench run whose walk ran six minutes. So
  take a small useful step at least every four minutes — `lint`, a line in DECISIONS.md, `appian-dev
  status`, a walker's interim findings — and when there is none, end the turn: a walker that finishes
  within five minutes resumes you cheaply with its notification.
- **End the turn to wait; never `sleep` or schedule a wakeup for a walker.** Each walker's notification
  resumes you when it finishes. A `sleep` holds the turn (the shell cuts it at two minutes) while the
  notifications queue behind it, and a wakeup that fires after the build is done starts a turn with
  nothing in it.

Then fix what they report here, where the files are, and re-walk only the scenarios the fix touches —
the same walker if it is still open, or a new one with the same brief cut down to those.

### Before you call it done

The runs that kept every scenario did each of these; the runs that lost scenarios skipped one.

1. **Build Reset (or whatever restores the spec's sample data) first**, run it locally and count the rows
   it restores, and later run it on the site the same way. A reviewer runs every scenario from it, so
   **run it twice in a row** — the second run starts from the rows the first wrote, which is the case
   that fails (a Delete Records node takes records of one record type; a branch's local store starts
   empty, so a local first run proves nothing about deleting). On the site ids are new after every
   Reset, while locally they come back the same: find a sample row by a field the spec names, not by
   the id it had last time.
2. **Sweep the site as every persona** (`appian-dev test -all -user a,b,c sites/<Site>.yaml`): each
   action the spec names must be listed on the page the spec puts it, for the persona it names, and
   absent for the others. Then **click every one of them as that persona** with `sail` — not by running
   its process. An action missing from the page is a failed scenario however well its process works.
3. **Submit every form empty**, with `sail`, and see "A value is required" on each required field. The sweep
   (`-all`) lists, per persona, which buttons of each form it reaches went through with nothing filled in —
   but does not yet judge which of those are mistakes: a Cancel with `validate: false` goes through by
   design. A button that saves the form's input without submitting needs `validate: true`.
   Then submit each form filled and see the row written, leaving the optional inputs empty in one run.
4. **Walk each scenario in the spec as its own persona**, including the admin's sub-screens, with
   `checkpoint`/`restore` around the writes. Re-run the sweep after a fix instead of re-loading pages.
5. **Every process model that carries logic has stored cases** (`data/process-params/`): one per path
   the spec names — each refusal, each branch, each e-mail — asserting the rows (`writes:`), the path
   (`reaches:`) and the message (`emails:`). The summary counts a model with none as having no case.
   Ad hoc runs you made along the way are not tests: nothing re-runs them.
6. **After the last merge, evaluate every page and form on the site** (`appian-dev test -adhoc -on
   remote`) — a few things fail only there. Fix and merge again.

Do not change the site's group memberships to act as a persona there — that alters who can see the
application's data — and do not widen a record type's security, a Reset gate or any other check to
your own account or group so that you can run it or so that a data comparison matches (a comparison
read through row security says so, and which account it read as), or add a process or rule to the application that
assigns roles or inspects memberships: each of those ships in the application and changes what the
spec's personas may do. Test personas locally, as the site's real accounts: fetch them into the branch
with `appian-dev checkout -app <uuid> -env <env> -sync-users` (`appian-dev users` prints the exact
command for this branch). On the site, test as yourself and say in your summary what only a persona on
the site could confirm.

### What a clean `check` does not judge

"Check clean and tests passing" means ready to merge, not ready to use. Before you finish, and above
all when the run ends before a merge:

- **Run `appian-dev lint`.** `check` does not run it, and it reports what the designer would flag, such as
  a loop that breaks the activity-chaining limit.
- **Treat `check`'s `not checked` and unknown lines as unjudged.** They do not fail the exit code.
- **The site's address may already be taken** on the target environment. Prefix it (`acme-cases`, not
  `case-management`), and do not hard-code the site's URL anywhere — a constant, a rule or an email
  body — or slice one URL into another. Build each link with `a!urlForRecord(…, targetLocation:
  'site!<Site Name>.pages.<page>')` or `a!urlForSite(sitePage: …)`: `process-models.md` → *Send
  E-Mail* has the recipe. A link to the new site makes a merge ring (site, page, record action,
  process, link). Merge them in one call: the merge creates the site first without the page that waits and
  adds it after. Link to a page other than the one showing the interface that starts the ring.
- **Memberships and sample rows are only in the branch.** A merge carries design objects. Say in your
  summary that they must be pushed after the merge (`push_data memberships=true`, `rows=true`).
- **A `NO_ERRORS` case proves only that the object evaluates.** Where the spec states a value, assert it
  with `EXPECTED_OUTPUT`. For a process, a stored case's `writes:` asserts the rows it wrote; an ad hoc
  run whose write failed with `PauseOnError: 0` still completes, and the summary counts it apart.
- **Do not pin sample ids in tests.** Ids never repeat, locally or on the site, but the two count
  separately: a row is id 3 in the branch and something else on the site, and a new id after every
  Reset. Find a row by a field.

## Merge

`merge_branch` writes the branch to the site. Merge the data layer (groups, constants, record types)
early, so the site holds the tables, then each finished area. An environment may let only a person
merge: then report what is ready and ask them to press Merge in the web interface. A merge's refusal
names the object and why; fix it and merge again. `branch-and-cli.md` → *Merging, Conflicts, and
Drift* for what the merge report says.

## Where to look for what this does not cover

| You are writing | Read |
|---|---|
| Send E-Mail, timers, subprocesses, Start Process, Delete Records | `process-models.md` → *Node Configuration Patterns* |
| A record type over an existing table, custom fields, record events | `record-types.md` |
| Charts, dashboards, wizards, KPI cards | `ui-patterns.md`, `components/chart-instructions.md` |
| A component's every parameter | `component-reference.md`, then `appian-dev functions -v a!<name>` |
| Role design and every security surface | `security.md` |
| Web APIs, integrations, documents, folders | `supporting-objects.md` |
| Rendering and testing in depth | `local-testing.md` |
