# Reference Map

Which reference answers which question. Look up the section a step needs — list a file's headings with
`grep -n '^##' references/<file>.md` — rather than reading references whole to prepare.

## By phase

| When to load | Reference |
|---|---|
| Orienting in an application: `overview.yaml`, `objects.txt`, the graph | `references/orientation.md` |
| Planning a multi-object change: dependency order, scope, `.devmcp/plan.yaml` | `references/change-planning.md` |
| A verb's detail beyond its `-h`; merging, conflicts, rebasing, drift; child branches | `references/branch-and-cli.md` |
| Interpreting a `check` or `lint` finding, and the fix loop | `references/validation-checkpoint.md` |
| Rendering and driving a page with `sail`; recording an `itest` transcript; undoing the rows and runs a session left behind | `references/local-testing.md` |
| Reviewing a change after making it | `references/change-review.md` |
| Writing the tour that hands a change back | `references/tours.md` |
| Deleting, renaming, or any other change you cannot take back | `references/confirmation-patterns.md` |

## By what you are building

| When to load | Reference |
|---|---|
| Creating or managing an application; prefix conventions and role groups | `references/applications.md` |
| Creating/modifying record types, fields, relationships, views, or actions | `references/record-types.md` |
| Designing a data model, choosing entity structure, or normalizing into lookup tables | `references/data-modeling.md` |
| Declaring a relationship, or querying across one | `references/relationship-patterns.md` |
| People the spec names by email: finding each one's account | `references/relationship-patterns.md` *When People Are Named by Email* |
| Requirements mention filtering, searching, faceted navigation, or record list dropdowns | `references/record-type-user-filters.md` |
| Interface types and workflows (Dashboard → Summary View → Form), and when to use each | `references/appian-workflow-patterns.md` |
| Creating/modifying interfaces or writing SAIL form expressions | `references/interfaces.md` |
| Interface pitfalls: card widths, chart data shapes, layout nesting, form submission | `references/interface-generation-checklist.md` |
| Creating record summary views (read-only detail pages showing related records) | `references/record-summary-views.md` |
| Building a dashboard, form layout, or summary view | `references/ui-patterns.md` |
| KPI cards, list cards, message banners, or tabs | `references/ui-patterns.md` plus the matching file in `references/patterns/` (`kpis.md`, `card_lists.md`, `messages.md`, `tabs.md`) |
| Building dropdown fields with Priority, Status, Type, Category lookups | `references/dropdown-patterns.md` |
| Building editable forms with Save buttons (inline writes vs process-based updates) | `references/write-records-patterns.md` |
| Designing an expression rule: when to extract one, inputs, naming, calling | `references/expressions.md` |
| An expression rule's file and its test cases | `references/expression-rules.md` |
| A decision table: what its file holds, which edits a merge carries, calling it | `references/decisions.md` |
| Creating/modifying process models, adding nodes, or wiring start forms | `references/process-models.md` |
| Creating/modifying sites or adding pages | `references/sites.md` |
| Creating constants, groups, folders, or documents | `references/supporting-objects.md` |
| Choosing field types, or type constraints (length, precision) | `references/field-types.md` |
| Configuring security roles, record-level security, or group hierarchy | `references/security.md`, `references/security-patterns.md` |
| Record events, event history, process mining (Process HQ). Requirements mention: auditing, activity log, event history, tracking changes | `references/record-events.md` |
| Auditing interfaces for accessibility, or building accessible interfaces (WCAG) | `references/accessibility-audit.md`, `references/component-checks.md`, `references/accessibility-reference.md` |

## Writing expressions

| When to load | Reference |
|---|---|
| Writing SAIL for an interface (layout, components, patterns) | `references/sail.md` |
| Using functions, operators, or type conversions | `references/function-reference.md`, `references/null-safety-patterns.md` |
| Avoiding a null reaching a function that rejects one — the most common runtime error | `references/null-safety-patterns.md`, `references/short-circuit-patterns.md` |
| Confirming a function or component exists before you use it | `SKILL.md` → *Looking Up a Function or Component* |
| Verifying SAIL component existence or finding a component's instruction file | `registry/components-registry.json` |
| Looking up a specific SAIL component's parameters | `references/component-reference.md` |
| Choosing an `icon` for rich text, a stamp, or a button | `references/rich-text-icon-aliases.md` (look the name up, don't guess) |
| A function's or system rule's parameters, as this site declares them (types, help text, valid values) | `appian-dev functions <name …>` (`-v` for each parameter, `-search <word>` to find one by what it does) |
| A process node type's inputs and outputs | `grep <type> .devmcp/node-types.txt`, or `appian-dev env -describe <type>` |
| Reading an uploaded file's contents (CSV, Excel, text, PDF) — not built in; which plugins do it | `references/supporting-objects.md` → Reading What Is Inside a Document |
| Querying record types with filters, sorting, relationships, aggregations (KPIs), or paging | `references/query-record-type-patterns.md` |
| Date/time filtering, arithmetic, or comparisons. Requirements mention: dates, times, today(), now(), date ranges, past/future dates, intervals | `references/date-time-patterns.md` |
| Detailed array, match or forEach patterns | `references/array-patterns.md`, `references/match-foreach-patterns.md` |
| A function this skill does not cover | `SKILL.md` → *Looking Up a Function or Component* |
