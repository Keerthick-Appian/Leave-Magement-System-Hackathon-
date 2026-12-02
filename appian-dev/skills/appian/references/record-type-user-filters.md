# Record Type User Filters

User filters let end users filter the record list via dropdowns or date pickers. They appear at the top of the record list and are configured on the record type itself.

## When to Add User Filters

Add user filters when requirements mention:
- "filtering capabilities" or "search and filter"
- "users should be able to filter by..."
- "sortable/filterable record list"

A filter names the field it filters on by **name** — `sourceField: status`, or `organization.name`
through a relationship — which is how a checkout writes it, and the merge resolves the name. So a
filter can be written in the same edit as the fields it names. A filter is matched to the site's by
its `name`: changing a filter's `name` by hand is a delete and a create.

A grid of your own over the record type (`data:` the record type or `a!recordData`) shows them only
when it names them, by each filter's `name`:
`userFilters: {'recordType!Case.filters.Status', 'recordType!Case.filters.Submitted Date'}`.
`check` refuses a name no filter has.

## Filter Types

| facetType | Use for | How it works |
|---|---|---|
| `LIST_OF_VALUES` | Text, status, category, user fields | Dropdown of the `options` you list, or of a related record type's rows |
| `DATE_RANGE` | Date or datetime fields | From/to date picker |
| `EXPRESSION` | Custom bucketing, computed filters | SAIL expression defines options and filter logic |

---

## LIST_OF_VALUES

Creates a dropdown of options. **It does not read the field's distinct values**: the choices are the
`options` the filter lists — or, with `useRelatedRecordValues` (below), one per row of the related
record type. A filter with `options: []` and no related record offers only "Any", on the site and
locally; `sail` shows it as `choices: 1=Any`.

### Schema

```yaml
user-filters:
  - name: Status
    facetType: LIST_OF_VALUES
    sourceField: status
    labelExpression: '"Status"'
    options:
      - labelExpression: '"Open"'
        operator: EQUALS
        value: '"Open"'
      - labelExpression: '"Closed"'
        operator: EQUALS
        value: '"Closed"'
    defaultOptionExpression: '"Open"'
```

Each option's `value` is an expression compared with `sourceField` by `operator`, and its
`labelExpression` is what the dropdown shows.

**Opening on an option** is `defaultOptionExpression`: an expression evaluated when the list first
renders, whose result is matched against the options' **labels** — `'"Open"'` above, or a list to open
on several. Not a position: an option is chosen by what it says.

**`labelExpression` is required.** It is the label users see over the filter, an expression evaluated
once with nothing in scope, and is almost always a text literal; files store it as
`labelExpression: '"Status"'`. Without it the record type saves and then the filter's own write fails
("A facet field requires a non-null label expression"), leaving the merge half done. `fv!value` is not
in scope there. A label for each option goes on the option. `appian-dev check` reports both mistakes
(`user-filter-label`).

### Optional Properties

| Property | Purpose |
|---|---|
| `allowMultipleSelections` | `true` (default) allows selecting multiple options |
| `useRelatedRecordValues` | `true` to take the options from a related record: `sourceField` is then this record type's own field holding the related record's key |
| `relatedRecordDisplayFieldName` | the related record's Text field to use as option labels, by dotted name (required with `useRelatedRecordValues`) |
| `relatedRecordSort` | `ASCENDING`, `DESCENDING`, or `UNSORTED` (required with `useRelatedRecordValues`) |

### Related Record Filters

To show a related record's values as the options (organization or department names rather than raw
foreign key ids), name **this record type's own key field** in `sourceField`, set
`useRelatedRecordValues: true`, and name the related field to show in `relatedRecordDisplayFieldName`:

```yaml
  - name: Organization
    facetType: LIST_OF_VALUES
    sourceField: organizationId            # this record type's field holding the organization's key
    labelExpression: '"Organization"'
    useRelatedRecordValues: true
    relatedRecordDisplayFieldName: organization.name   # relationship, then the field to show
    relatedRecordSort: ASCENDING
```

### How the name is stored

- `sourceField` is stored as `sourceRef`, and `relatedRecordDisplayFieldName` as
  `relatedRecordDisplayField`: a field's uuid, or `<relationship-uuid>/<field-uuid>` for a dotted
  name. A checkout writes the name back wherever the branch can say which field is meant.
- Write **one spelling, never both** — a file setting `sourceField` and `sourceRef` is refused
  rather than reconciled, since there is no way to tell which one you meant.
- `appian-dev check` reports a name that matches no field, offline, before any merge — and
  reports a *name* left in `sourceRef` as well.

---

## DATE_RANGE

Creates a from/to date picker that filters records within a date window.

### Schema

```yaml
  - name: Submitted Date
    facetType: DATE_RANGE
    sourceField: submittedOn
    labelExpression: '"Submitted Date"'
```

### Optional Properties

| Property | Purpose |
|---|---|
| `startDateExpression` | Default "from" date when the record list loads (SAIL expression) |
| `endDateExpression` | Default "to" date when the record list loads (SAIL expression) |

Example default window — the last 30 days: `startDateExpression: today() - 30`, `endDateExpression: today()`.

---

## EXPRESSION

Fully custom filter using SAIL. You define both the options shown to users and the filter logic applied when selected. Use for custom bucketing, computed values, or filters that don't map to a single field.

### Schema

```yaml
  - name: Priority Level
    facetType: EXPRESSION
    labelExpression: '"Priority Level"'
    expression: a!recordFilterList(name: "Priority Level", options: {...})
```

The `expression` must evaluate to either:
- `a!recordFilterList()` — for list-style options
- `a!recordFilterDateRange()` — for expression-driven date range

**Opening on an option** is `a!recordFilterList`'s `defaultOption`, and it is the option's **name**:
`defaultOption: "Active"` for an `a!recordFilterListOption(name: "Active", …)`. A number is not a
position — `defaultOption: 2` matches no option's name, so the filter opens at "Any" with nothing said.
The filter's own `defaultOptionExpression` is not read for an EXPRESSION filter.

### Example: numeric range buckets

```
a!recordFilterList(
  name: "Amount",
  options: {
    a!recordFilterListOption(
      id: 1,
      name: "Under $1,000",
      filter: a!queryFilter(field: 'recordType!Order.fields.amount', operator: "<", value: 1000)
    ),
    a!recordFilterListOption(
      id: 2,
      name: "$1,000 - $10,000",
      filter: a!queryFilter(field: 'recordType!Order.fields.amount', operator: "between", value: {1000, 10000})
    ),
    a!recordFilterListOption(
      id: 3,
      name: "Over $10,000",
      filter: a!queryFilter(field: 'recordType!Order.fields.amount', operator: ">", value: 10000)
    )
  }
)
```

Each option has an integer `id`, a `name`, and a `filter`. `between` takes `{lower, upper}`; `in` takes a list. Other common shapes:

| Filter | Options |
|---|---|
| Status groups | "Open" → `a!queryFilter(field: 'recordType!Submission.fields.statusId', operator: "in", value: {cons!CM_STATUS_NEW_ID, cons!CM_STATUS_IN_REVIEW_ID})`; "Closed" → the same with the closed status ids |
| Boolean as friendly labels | "Active" → `isActive` `=` `true`; "Inactive" → `isActive` `=` `false` |

Write the expression as one string in the filter's `expression` property, as in the schema above.

### When to Use EXPRESSION vs LIST_OF_VALUES

| Scenario | Use |
|---|---|
| Filter by a field's known values (status, category) | `LIST_OF_VALUES`, listing them as `options` |
| Filter by date window | `DATE_RANGE` |
| Group values into buckets (salary ranges, age bands) | `EXPRESSION` |
| Boolean field with friendly labels ("Active"/"Inactive") | `EXPRESSION` |
| Combine multiple fields in one filter option | `EXPRESSION` |
| Filter by computed value or expression | `EXPRESSION` |

Prefer `LIST_OF_VALUES` and `DATE_RANGE` when possible — they're simpler and require no SAIL. A `LIST_OF_VALUES` filter's options are the ones it lists, though, so a value added to the data later needs an option added to the filter; only a related record filter follows its rows. Use `EXPRESSION` only when the guided types can't express the filter logic.

---

## Design Guidance

- Create one filter per meaningful filterable dimension (status, category, date, assignee)
- Filter `name` should be a user-friendly label (e.g., "Status", "Submitted Date")
- Add filters after relationships are established if filtering on related fields
- For foreign key fields that reference a lookup table, use `useRelatedRecordValues: true` to show human-readable labels instead of IDs
