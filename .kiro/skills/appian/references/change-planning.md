
## Environment Discovery

The branch directory *is* the inventory. Discovery is listing directories and reading files, and it costs nothing — so the question is not what you are allowed to look at but what is worth reading before you plan.

### Getting a Branch

1. `list_branches` — is the application already checked out, and where?
2. If not: `listApplications` finds it and its `appUuid`; `checkout_branch` brings it down. **`checkout_branch` overwrites**, and over local edits it would replace it is refused rather than silently taking them — so on an existing branch directory read `branch_status` first and decide between merging them, `rebase_branch`, and `overwriteLocal=true`.
3. `branch_status` — what is already edited and what is a draft. Its default compares with the version checked out, which is the free reading; `against=origin` costs a request per object and adds what has drifted on the environment since. Plan around what it says rather than into it.

### What to Read

- **The collection directories** — `constants/`, `expression-rules/`, `web-apis/`, `interfaces/`, `record-types/`, `process-models/`, `integrations/`, `connected-systems/`, `documents/`, `folders/`, `groups/`, `sites/`, `portals/`, `data-types/`. Listing one answers "does this already exist" and "what is it called here". `data-types/` is read-only — appian-dev does not write a data type yet, so plan around one rather than into it
- **The object being modified** — read the file. It is the current state; there is nothing to fetch
- **A record type's source configuration** — `sourceType`, `tableName`, `dataSourceName`, `schema` are at the top of its file, and they are read-only
- **Existing groups and folders** — an application already has Administrators and Users groups and default rule/document/process-model folders; they are in `groups/` and `folders/`
- **`.devmcp/graph.json`** — the application's reference graph as it stood at checkout time, useful for "what points at this object". It is a snapshot of the environment and knows nothing about your local edits; for the current, environment-wide answer use `getObjectDependents`

Two things the files do not answer, both tool questions for the `appian-server` skill (DevMCP): **application membership** (`listApplicationObjects`) and **what depends on an object outside the branch** (`getObjectDependents`).

### Discovery Scope Rules

- **Single-field fix**: read the one file
- **Adding a field to a record type**: read the record type's file — the `fields` section shows what is there and the source configuration shows what it is built on
- **Adding a new record type**: list `record-types/` (avoid duplicates). `dataSourceName` is not something to discover — the skeleton fills it in from a record type the branch already has, or from the environment's only data source. The one case it cannot decide is an environment with several, where the create is refused and lists them; `appian-dev env` lists them too, by the **name** the field takes (the create refuses a data source's uuid)
- **New interface referencing record types**: read the record types you will bind to (write fields by name: `'recordType!X.fields.name'`), grep `expression-rules/` for logic to reuse, list `interfaces/` to avoid duplicating one
- **Full application build**: list every collection directory once. On a greenfield application that is nearly empty, which is itself the answer

## Scope Determination

Match the plan's scope to the request. Don't over-plan a small change; don't under-plan a large one.

### Sizing the Plan

- **Single-object change** (add a field, fix a label, update an expression): plan the one change directly. No dependency ordering needed. Discover the object, make the change.
- **Multi-object change** (add a record type with a form and process model): plan the objects in dependency order. Identify which objects need to be created and which already exist.
- **Full application** (greenfield build from requirements): plan all layers — data model, security, interfaces, workflows, site. Use the full dependency ordering below.

### What a Plan Should Include

1. **Objects to create** — listed in dependency order, with enough detail to execute (names, key configuration)
2. **Objects to modify** — what changes and why
3. **Objects that already exist** — confirmed via discovery, no action needed
4. **Manual steps** — anything the tooling can't automate (see untooled object types below)
5. **Dependencies between steps** — which steps must complete before others can start

### What a Plan Should NOT Include

- Exhaustive discovery of objects unrelated to the task
- Speculative objects "in case we need them later"
- Detailed SAIL expressions or process model node configurations — those belong in execution, not planning
- Duplicating guidance that lives in domain skills — the plan identifies *what* to build; domain skills guide *how*

## Recording the Plan

Write the plan to `.devmcp/plan.yaml` in the branch directory before executing a multi-object change. That path is not a convention — it is the one file the branch's map reads, and it draws the plan **over the application graph**, so the developer reviews your intent as a picture of their own app rather than as a paragraph of prose. A single-object change does not need one.

```yaml
goal: Let a case be reassigned, with an audit trail
changes:
  - op: create
    type: RECORD_TYPE
    name: CM Case Assignment
    note: one row per reassignment, FK to CM Case
  - op: modify
    type: RECORD_TYPE
    name: CM Case
    uses: [CM Case Assignment]
    note: add assignedTo (USER) and the relationship to the new record type
  - op: create
    type: PROCESS_MODEL
    name: CM Reassign Case
    uses: [CM Case, CM Reassign Case Form]
  - op: create
    type: INTERFACE
    name: CM Reassign Case Form
    uses: [CM Case]
  - op: create
    type: EXPRESSION_RULE
    label: assignment eligibility rules
    count: "2-3"
    note: exact split not decided yet
```

**The grammar.** Top level is `goal` (one line) and `changes` (a list). An entry's keys are `op`, `type`, `name`, `uuid`, `label`, `count`, `uses`, `note` — nothing else, and an unknown key is reported with its line number rather than quietly dropped.

| Key | Meaning |
|---|---|
| `op` | `create`, `modify` or `delete`. Required. A rename is a `modify` whose `note` says so |
| `type` | The object type in graph vocabulary: `RECORD_TYPE`, `INTERFACE`, `EXPRESSION_RULE`, `PROCESS_MODEL`, `WEB_API`, `CONSTANT`, `SITE`, `SITE_PAGE`, `INTEGRATION`, `CONNECTED_SYSTEM`, `DOCUMENT`, `FOLDER`, `GROUP`, `RECORD_VIEW`, `RECORD_ACTION`, `RECORD_FILTER`, `DECISION`, `PORTAL`, `PORTAL_PAGE`. Required, even on a placeholder |
| `name` | The object's name, matched against the graph by name. Required for `modify` and `delete` |
| `uuid` | Only for an existing object whose name is ambiguous. Secondary to `name`, not a substitute for it |
| `uses` | What this object will reference, **by name** — the plan's edges. `[A, B]` or a `- ` list. May name existing objects, other entries, or a placeholder's `label` |
| `label`, `count` | Placeholder only (see below); on a named entry they are reported and ignored |
| `note` | Free text: why, or what the modification is. Displayed, never interpreted |

**A `create` entry with no `name` is a placeholder** — that is the whole mechanism, an absence rather than a flag. Use one when you know you will need some objects of a type but not yet which: give it a `label` ("assignment eligibility rules") and a `count` written as you would say it (`"2"`, `"2-3"`, `"several"` — it is a string and is displayed, never computed with). `modify` and `delete` cannot be placeholders; there would be no object to point at.

**Nothing in a plan is addressed by uuid unless it already exists.** An object you are about to create has no uuid, and inventing one would assert an identity that does not exist.

Keep the plan current as you work — filling in a placeholder's `name` is what turns it into a real entry, and it is the same edit either way.

## Dependency Ordering

When a change involves multiple object types, this is the order their references imply. A single-object change skips this entirely. A multi-object change uses only the relevant subset. It is the order a merge derives on its own, so it is here to be understood rather than followed.

The order applies to **merges**, not to file edits — and `merge_branch` applies it for you. Creating every draft first and then writing the files in any order is fine, because a draft's `localId` is a reference an unmerged file can carry: each file swaps its local ids for real uuids at its own next merge. A `merge_branch` with no `uuid` reads those references and dispatches each object after the objects it references, then goes round again over anything a mutual reference forced it to hold back. So a chain of new objects needs one call, not one call per link, and the order below is what the sort derives rather than a sequence to execute. What still fails is a reference to a draft you did **not** ask to be merged — `merge the drafts it references first: …`; the fix is to include that object in the merge, not to call again.

1. **Application** — creates the default groups (Administrators, Users) and default folders (rules, documents, process model), so plan groups and folders only beyond those
2. **Groups and folders** — role-based groups only when the task requires role-specific security; sub-folders only when it requires document or rule organization
3. **Constants** — group references, configuration values, and the reference-table ids that code compares against (`cons!PREFIX_STATUS_OPEN_ID`); they must exist before any `cons!` reference
4. **Connected systems, then integrations** — before the record types, rules and process models that use them
5. **Record types** — with all their fields, in one file each
6. **Record type relationships** — a section of the same file, but a second pass: a relationship names the target's *field* uuids, and those exist only after the target record type has been merged. This skill's convention declares both sides, in the two files (`relationship-patterns.md`)
7. **Decisions** — before the expression rules that call them
8. **Expression rules** — may reference record types via `recordType!` and constants via `cons!`
9. **Interfaces** — may reference expression rules via `rule!`, record types, and constants
10. **Process models** — reference interfaces (start forms, User Input Tasks), expression rules, record types (Write Records nodes) and constants
11. **Record type actions, views and user filters** — after the process models and interfaces they point at
12. **Web APIs** — expression bodies may reference record types, expression rules, and constants
13. **Portals and sites** — reference interfaces as page targets; page visibility may reference group constants
14. **Documents** — rarely referenced by other design objects during creation

### Key Ordering Rules

- A relationship can be *written* as soon as both record types exist as files, by naming each end's field rather than its uuid (`references/branch-basics.md`) — but it cannot be *dispatched* until the target record type is merged, because the server validates the target's field uuid. Since both ends are declared by convention, a new pair names each other and no dispatch order puts either second: one of them has its relationship held back and written by a second pass of the same call. Never an edit, and normally not a second call
- An interface's `inputs` and its `expression` are the same file and go in one merge; the inputs are what type the `ri!` bindings, so write both together
- Groups and constants must exist before visibility expressions or security configurations that reference them
- Process model folders must exist before process models can be created in them
- The interface must exist before a process model references it as a start form or User Input Task — as a merged object, or as a draft whose `localId` the process model carries and which is merged first
- When requirements mention "filtering", "search and filter", or "filterable record list", plan user filters on the record type — add them after fields and relationships exist (see `references/record-type-user-filters.md`)

## Application Inventory Management

Every object created for an application should be associated with that application. Membership is an application-level fact, so it is not something the branch files record — and it is the one part of a build that stays a tool question.

- **The merge handles it** — a draft naming no `appUuid` is created with the branch's, so an object created in the branch lands in the application's inventory and gets the application's default security, then its kind's default from `security.yaml`. There is nothing for you to pass
- **An object created some other way** — `addObjectsToApplication` with the object's uuid and type identifier (below)
- **Verify** — `listApplicationObjects(appUuid)`. `branch_status` cannot tell you this; nothing in the files does

### Object Type Identifiers

When adding objects to an application inventory with `addObjectsToApplication`, each object needs a type identifier:

| Object | Type Identifier |
|---|---|
| Constant | `CONSTANT` |
| Interface | `INTERFACE` |
| Process Model | `PROCESS_MODEL` |
| Expression Rule | `EXPRESSION_RULE` |
| Record Type | `RECORD_TYPE` |
| Site | `SITE` |
| Group | `GROUP` |
| Data Type | `DATA_TYPE` |

## Reviewing the Plan Before You Present It

Read the plan back once, looking for the things a plan gets wrong that execution will not fix for
you. For a small change that is three questions: is it the right object, does anything it depends on
not exist yet, and does it break an existing reference?

For a multi-object change, also:

- Are the objects in dependency order, with no cycle?
- Is anything required missing — a process model behind a form, an interface behind a site page, a
  GROUP constant for every group an expression will name?
- Do the names follow the application's prefix?
- Is each relationship declared on both sides (the convention), or at least on every record type a query traverses from?

For a full application build, walk the layers:

- **Data model** — normalized entities, junction tables for many-to-many, a primary key and audit
  fields on each, and a reference table for each status or other managed value set
- **Security** — a group per role in the requirements, and visibility expressions planned for
  admin-only pages
- **Interfaces** — a dashboard, a summary view and a form for each record type users touch, and
  forms that handle create *and* update
- **Workflow** — a process model behind every form, including its cancel path
- **Site** — every user-facing interface has a page, in an order that makes sense (dashboard first,
  admin last)
- **Completeness** — walk the requirements point by point and confirm each maps to a planned object

What this review is *not* for: predicting whether the SAIL will work. That is what validating and
rendering answer, and they answer it better.

## Handling Untooled Object Types

The branch covers most of the object types a build touches, but not all of them, and a few it checks out but cannot write. Appian's design object model is larger, and a task that needs one of the rest has to say so: include it in the plan at its position in the dependency order and mark it as a manual step in Appian Designer.

### Kinds That Are Not Ordinary Files

Every kind in the order above is an ordinary file in the branch, except the ones below. **(read-only)** means it checks out but cannot be written back, so a change to it is a manual step in Designer.

| Object type | In the branch | Place in the order |
|---|---|---|
| Application | no file — created with `createApplication` (`appian-server` skill); a checkout is *of* one | first |
| Connected systems | `connected-systems/`. Credential properties read back as `"********"`; leaving the mask alone preserves the stored secret | with integrations, step 4 |
| Data types (CDTs) | `data-types/`, **(read-only)** — checked out so a plan and an expression can be read against the real field names and types; creating or changing one is a Designer step, because appian-dev does not write data types yet | after constants |
| Data stores | `data-stores/`, **(read-only)** — appian-dev does not write data stores yet, so a new one is a Designer step. A database-backed record type needs none | after the data types they persist |
| AI skills | `ai-skills/` — editable, but cannot be created or deleted from the branch (`branch-basics.md`) | before the process models whose nodes use them |
| Record views | the `views` section of the record type file; the view's `uiExpr` calls the interface that renders it. Their **order** is preserved on checkout but never re-applied by a merge, so reordering views is `reorderRecordTypeViews` | step 11 |
| Record actions | the `actions` section of the record type file, pointing at a process model by uuid. `actionType` is fixed at creation | step 11 |
| Portals | `portals/`, with their pages. A portal is served on the public internet, its pages always display an interface, and it reads Appian data as a service account. Its **published state** is not in the file — the server changes it with nobody writing — so taking a portal live is `publishPortal` / `unpublishPortal` (or Designer), never an edit | step 13 |
| Documents | `documents/`, **metadata only** — the bytes are not in the file | last |

### How to Handle Manual Steps

When the plan includes untooled object types:

1. **Include them in the plan** at the correct position in the dependency order
2. **Mark them clearly as manual** — the developer needs to know which steps require their intervention. In `.devmcp/plan.yaml` that is a `note`: the plan format has no manual flag, and it accepts a `type` outside its own vocabulary (`DATA_STORE`, `AI_SKILL`), drawing it in a default band rather than rejecting it
3. **Continue with automatable steps** — don't block the entire plan because one step is manual
4. **Document what the manual step needs** — provide enough detail (name, purpose, configuration requirements) for the developer to complete it
5. **Note downstream dependencies** — if a branch object depends on a manual or read-only one (e.g., a record type whose source is a standalone data store, or a process model that persists a new CDT), flag that the file may need a second edit once the manual step is done

