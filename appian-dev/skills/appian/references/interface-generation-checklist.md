# Interface Pitfalls

The mistakes that make a generated interface wrong rather than invalid — most of them validate
cleanly and then render as an empty card, a wrapped row of KPIs, or a Save button that saves
nothing. Read the ones that apply to what you are building, write the interface, then drive it
(`local-testing.md`) and see. Record references below use the name form a branch file holds
(`'recordType!Case.fields.title'`); the merge qualifies them.

---

## Static data or record data — pick one per component

Mixing the two shapes is the single most common interface error, because each half is valid on its
own.

| | Charts | Grids |
|---|---|---|
| **Literal data** | `categories` + `series` (pie: `series` only) | `data:` a local variable |
| **Record-backed** | `data: 'recordType!Case'` + the chart type's config (`config: a!columnChartConfig(…)`) | `data: 'recordType!Case'` or `a!recordData(…)` + `columns` of `a!gridColumn(…)` |

Never `categories` with `config`, and never `data` (an array) with `values` — `values` is not a
parameter of anything.

### Charts, in detail

Full chart details: `components/chart-instructions.md`. Every chart has a `label` (hide it with
`labelPosition: "COLLAPSED"` if needed).

**Column, line, bar, area — literal data:** `categories` is an array of labels; each
`a!chartSeries(label, data, color)` has a `data` array the same length as `categories`.

**Pie — literal, hardcoded:** `series` only, no `categories`. Each `a!chartSeries` is **one slice**
and its `data` is a **single number**, not an array.

**Pie — literal, dynamic:** `series: a!forEach(items: local!data, expression: a!chartSeries(label:
fv!item.labelField, data: fv!item.valueField))`, with `colorScheme` for colours. Each iteration is
one slice.

**Record-backed:** `data` plus the chart type's own config — `a!columnChartConfig`,
`a!barChartConfig`, `a!lineChartConfig`, `a!pieChartConfig`, …; there is no generic
`a!chartConfig`. Group by a Text or Date field, never an integer id; measures must be numeric with a
valid aggregation function.

---

## Layout

**Pick a top-level layout deliberately** (`component-reference.md` "Top-Level Layouts"):
`a!headerContentLayout` for dashboards, landing pages and summary views, `a!formLayout` for
something with submission buttons (title in `titleBar`), `a!wizardLayout` for multi-step forms,
`a!paneLayout` for two or three independently scrolling panes. `a!formLayout` cannot be nested
inside another.

**Every component needs a parent layout.** Cards go inside `a!cardGroupLayout`; components go
inside a `a!cardLayout` or `a!columnLayout`.

**KPI rows and side-by-side charts use `a!cardGroupLayout`, with `cardWidth` chosen by card
count**, or the row wraps — `layouts/card-layout-instructions.md` "Choosing cardWidth Based on Card
Count" (4 KPIs → `"NARROW"`; 2 charts → `"MEDIUM_PLUS"`). `"NARROW_PLUS"` with four cards wraps to
two rows — the most common version of this.

**The two width vocabularies are not interchangeable.** `a!sideBySideItem` takes `"AUTO"`,
`"MINIMIZE"`, `"1X"`…`"10X"` — not `"NARROW"` or `"MEDIUM"`. `a!columnLayout` takes `"AUTO"`,
`"NARROW"`, `"MEDIUM"`, `"WIDE"` and the rest of its list in `component-reference.md`.

---

## Parameters, colours, icons

Check parameters against the component's instruction file or `component-reference.md` — the
recurring wrong four (`formLayout(label:)`, `sectionLayout(showBorder:)`,
`dropdownField(readOnly:)`, `checkboxField(readOnly:)`) and the components that do not exist are in
its "Components and Parameters to Check First". `values` is not a parameter of `a!chartSeries` or of
anything else. Functions that do not exist, or exist only with a plug-in (`regexmatch()`), are in
`function-reference.md`.

**Colours:** hex starts with `"#"` — `"#3B82F6"`, not `"3B82F6"`; 6 digits is conventional, and
3-digit `"#3B8"` is also accepted. Semantic colours (`"STANDARD"`, `"ACCENT"`, `"POSITIVE"`,
`"NEGATIVE"`, `"WARN"`, `"SECONDARY"`) vary by parameter, so check the component's own list. CSS
names such as `"RED"` are rejected with an error — except chart series colours, which have their own
named palette (`components/chart-instructions.md`).

**Icons:** look every name up in `rich-text-icon-aliases.md` —
`grep -x '<name>' references/rich-text-icon-aliases.md` prints it when it is valid and nothing when
it is not. Names from other icon sets often differ (`bar-chart`, not `chart-bar`).

---

## Accessibility basics

- Every input has a `label`, including inputs in editable grid rows (hide it with
  `labelPosition: "COLLAPSED"`, never omit it)
- Icon-only buttons have `accessibilityText`; icon-only links have `altText` or `caption`
- Every chart has a `label`; headings are `a!headingField`
- The full rule set is for audits: `accessibility-reference.md`

---

## Null safety

Most runtime errors in a rendered interface are a null reaching a function that rejects one, and
an empty array is not the same as null.

```sail
if(a!isNullOrEmpty(local!data), {}, /* safe operation */)
if(a!isNullOrEmpty(local!items), null, index(local!items, 1, null))
```

`{}` for an empty array default, `null` for a missing single value. Never assume a list has a
first element. Full patterns: `null-safety-patterns.md`.

---

## Variables

`fv!item` and `fv!index` exist only inside `a!forEach` / `apply`. `fv!index` is **1-based**. Local
variables always carry the `local!` prefix — a bare name is not a variable.

---

## Record data queries

```sail
a!recordData(
  recordType: 'recordType!Case',
  filters: a!queryFilter(…),          /* optional */
  fields: 'recordType!Case.fields.…', /* optional */
  relatedRecordData: a!relatedRecordData(…)  /* optional */
)
```

**Those four parameters are the whole list.** `a!recordData` takes no `pagingInfo`, no `sorts` and
no `limit` — **sorting and paging belong to the component**, as `initialSorts` and `pageSize` on
`a!gridField`: `a!gridField(data: a!recordData(…), pageSize: 25, initialSorts: a!sortInfo(field: …,
ascending: false), …)`. And because `a!recordData` is a rule rather than a function, a keyword it does not
declare is dropped *unevaluated*: `pagingInfo:` here is not an error, it simply does nothing, and
the grid renders unsorted with nothing to explain why.

An **array-backed** grid is the other half of the trap: its sort rides in a `pagingInfo` (and it
carries no `recordActions`). So the two grid shapes take sorting differently — picking a shape (the
table at the top of this file) also picks where the sort goes, and a rewrite from one shape to the
other has to move it.

- **Relationship navigation** is one path in dot notation:
  `'recordType!Case.relationships.assignedToUser.fields.firstName'`. The relationship has to exist in
  the record type's file — do not invent a name.
- **Filters:** the field must exist, the operator must suit its type (`"="` for Text, `"between"`
  for Date), and the value must match the field's type.
- **Past dates** use `a!subtractDateTime(startDateTime: today(), days: 7)`, with named parameters;
  `a!addDateTime()` is for future dates, not negative days.
- **Aggregations** built with `a!aggregationFields()` and `a!grouping()` sort by the **alias**, as
  a text string: `sort: a!sortInfo(field: "myAlias", ascending: true)` — not by a field reference.

---

## Forms with a Save button

`submit: true` with no `saveInto` is valid on a process form (start or task form): it validates, then
completes the form and hands the rule-input values back to the process. It writes nothing itself, so
either the process writes the record from the form's outputs or the button's `saveInto` does the
write. On a site page or record view there is no process to submit to, so the button must do the
write in `saveInto`. Which write path applies is decided by what the
write *does*, not by which objects the branch already has:

- **The write carries anything besides the write** — an approval or task, a notification, a second
  record type, a record event, an integration, a rule that decides what to write, anything that
  continues after the form closes → `a!startProcess()` with the process model constant. Parameter
  names must match the process variables, and the record id plus the changed fields have to be
  passed. **If that model does not exist, write it** (Start → Write Records → End, plus the
  workflow) — a missing object is not a reason to change the design, and the model runs locally
  by naming it: `appian-dev test process-models/<file>.yaml`.
- **The write is the whole story** — some fields on one record type and nothing else →
  `a!writeRecords()` with a record constructor. **Include** the primary key when updating;
  **omit** it when creating (it is generated). Use full field references
  (`'recordType!Name.fields.fieldName'`) and generic record type names — no uuids in the SAIL you
  write by hand.

In a new application no process model exists yet, so asking "is there one?" first makes every write
inline, including the ones that should not be.

Handle both outcomes: a `local!saveSuccess` set by `onSuccess`, a `local!saveError` capturing
`fv!error` in `onError`, and an `a!messageBanner` for each (not a tinted card or coloured rich text),
with `announceBehavior: "DISPLAY_AND_ANNOUNCE"` because it appears after an action.
`validate: true` on the button runs validations first; `style: "SOLID"` marks the primary action.

Details: `write-records-patterns.md`.

---

## Do not rebuild what the platform provides

No custom user-identification UI, language selector, or site-level navigation chrome (app header,
site menus, breadcrumbs, "Back to Dashboard" links) — the platform provides them. Tabs, wizard steps
and process routing are fine. The full list: `appian-workflow-patterns.md` "Platform-Provided
Features". If the requirements ask for one, say it is already provided rather than building a second
copy.

---

## Extract long logic into a rule

A calculation over about three lines, a reusable transformation, a complex validation, or data
formatting used more than once belongs in an expression rule — note the name and inputs as you go
and create it alongside the interface. An interface that carries its logic inline cannot be tested
except through the page.
