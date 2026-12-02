# Process Models

## In one screen

Read this, then only the section your step needs (`grep -n '^##' process-models.md`).

- **Write the model, then `appian-dev new -adopt` it** (or start from `appian-dev new processModel "PREFIX
  Do Thing"`): adoption adds the alert group, and the merge creates the model in the application's
  process model folder when the file names none. `build-playbook.md` has a
  verified create flow and review flow. Every node needs `id` (unique integer), `type` (the node
  type's localId), `name` and `coordinates`. Every connection is `{targetNodeId: N, activityChained:
  true|false}`, and an end event's `connections` is `[]`. Chain only up to the next thing the user
  sees; leave background work (imports, bulk writes, notifications) unchained or in an asynchronous
  Start Process — see "`connections`" below.
- **A node type's inputs and outputs are in `.devmcp/node-types.txt`** (`grep <type>`), or `appian-dev env
  -describe <type>`. Names go under `data.inputs` and `data.outputs` exactly as listed. Your own go under
  `customInputs` and `customOutputs`. An input listed as `needs a value` must have one.
- **`expression: =pv!x` is evaluated; `value:` is a literal.** A gateway branches through
  `decision.conditions`, and each condition's target needs a connection. A script task writes through
  `data.customOutputs`.
- **Check, then run it locally**: `appian-dev check` refuses what the site refuses of a model's structure
  and its nodes. `appian-dev test process-models/X.yaml -input k=v` runs it on the branch's data, with no
  server. **Then keep it**: a case in `data/process-params/X.yaml` (inputs, task answers, and the rows,
  e-mails and path it must produce) re-runs in every `appian-dev test`. See "Stored cases".
- **A write that can fail needs a route.** Set `PauseOnError: 0` on the Write or Delete Records node,
  save `ErrorOccurred` into a pv, and put a gateway on that pv straight after the node — on every write
  after an "in progress" status, not just the first. The failure branch ends in something a person sees:
  set the status, then a Send E-Mail (or a task) to the support group quoting `Error`. Without the route a
  failure pauses the process half-way; with `PauseOnError: 0` and no gateway it is swallowed, and `lint`
  says so (`unreadErrorOutput`). See "Schema-defined inputs pattern" below.
- **Send E-Mail**: `From` is a sender option, and `BodyHTML` is built with a function call. See "Send
  E-Mail".
- **Once a model has merged, edit its checked out file; do not regenerate it.** A file written from scratch
  is a create's shape: it carries `errorAlertGroupUuid`, which only a create takes, and drops
  the fields a checkout wrote and the site keeps (`creator`, `priority`, `timeZoneId`, …) — `check` refuses
  each as a read-only or create-only edit. Edit the checked out file in place (`build-playbook.md` → *Writing files* for the batch form), adding or
  changing its nodes and variables, and give a new node a new `id`.
- **Pitfalls that cost a merge**: `data.outputs` on a script task, a flat `startForm`, a `saveInto` field
  path (not run locally), a node type changed under the same id (use a new id). See "Common Pitfalls".

## Table of Contents

- [The Object File](#the-object-file)
- [Two Surfaces, Two Shapes](#two-surfaces-two-shapes)
- [Naming Conventions](#naming-conventions)
- [Required Configuration](#required-configuration)
- [Process Variables](#process-variables)
- [Start Forms](#start-forms)
- [Nodes and Flow](#nodes-and-flow)
- [Custom Inputs and Outputs](#custom-inputs-and-outputs)
- [Node Configuration Patterns](#node-configuration-patterns)
- [Flow Patterns](#flow-patterns)
- [Complete Example: Form → Cancel Check → Write](#complete-example-form--cancel-check--write)
- [Running a Model Locally](#running-a-model-locally)
- [Security](#security)
- [Updating Process Models](#updating-process-models)
- [Common Pitfalls](#common-pitfalls)

## The Object File

`process-models/ACME_Create_Case.yaml`. `appian-dev new processModel` writes a Start Node, an End
Node and the connection between them — the minimum the create accepts — and you add the rest:

```yaml
name: ACME Create Case
description: ""
errorAlertGroupUuid: <group uuid>          # appian-dev uuid "<group name>"
nodes:
  - connections:
      - activityChained: true
        targetNodeId: 1
    coordinates:
      - 112
      - 112
    id: 0
    name: Start Node
    type: core.0
  - connections: []
    coordinates:
      - 400
      - 112
    id: 1
    name: End Node
    type: core.1
```

A draft names no `appUuid` or `parentFolderUuid`: its create is given the branch's application and that
application's process model folder. That is the file as a checkout writes it: `name` and `description` first and the other top-level keys in alphabetical order, keys inside a node alphabetical, two-space indent. The examples
below are in reading order instead (`id`, `type`, `name`, `coordinates`, `connections`, then the
tabs), because a node is easier to read that way. Write them however you like and run
`appian-dev fmt` before merging — it restores the canonical order, so the file compares clean against
what a fresh checkout would have produced and a later diff shows your edit rather than the reordering.

Also in the file after a checkout, each read and none of them writable: `creator`,
`errorAlertGroupName`, `notificationSettings`, `runtimeName`, `lanes`.

## Two Surfaces, Two Shapes

Two things read a process model, and they do not accept the same document. The plugin's JSON API is
what a merge sends; the branch file is what the local runtime (`appian-dev test`, the local render)
reads. Where they differ, **write the shape a checkout writes** — that one is accepted by both.

| | Branch file, and what a checkout writes | Plugin JSON API also accepts |
|---|---|---|
| `name`, `description`, node `name` | a locale map: `{en_US: Create Case}` | a plain string, which the create stores under the site's primary locale |
| `startForm`, node `forms` | locale-keyed: `startForm: {en_US: {interfaceUuid: …}}` | the flat `{interfaceUuid: …, inputMap: …}`, stored under the site's primary locale |
| error-alert group | `errorAlertGroupName`, read-only | `errorAlertGroupUuid`, required on create |
| variable `type` | `Text`, `Number (Integer)`, `recordType!<name>` | the same names, case-insensitively — so `TEXT` works and `NUMBER` does not — and a record type as `{urn:com:appian:recordtype:datatype}<uuid>` |

A flat `startForm` or node `forms` is the one row where the local runtime relented rather than the
document changing: it reads the flat shape too, as the `en_US` form, because the server accepts it and
refusing it failed the decode of the **whole document** — so one field in the wrong shape read as a
corrupt model. Write the locale map anyway. It is what a checkout writes, so a hand-written flat form
turns into a map on the next round trip and shows up as a diff you did not make.

A form is either the map or one bare form, and nothing else: a `startForm` that is neither — a string,
a list, a map whose values are not forms — is still refused, and the message names the line.

## Naming Conventions

- **Prefix**: Application prefix + space (e.g., `CM `)
- **Pattern**: `PREFIX ActionName` in Title Case
- **Name describes the business action**
- **Examples**:
  - `CM Create Case`
  - `CM Reassign Case`
  - `CM Close Case`
  - `CM Send Notification`

## Required Configuration

Every process model needs:
- `name` — follows naming conventions
- `description` — what it does and when it runs
- `parentFolderUuid` — a **process model folder**, not a regular folder. A content folder's uuid is
  rejected with "Regular folders cannot contain process models". A branch that checked out its
  application already knows the folder, and a draft naming none is created in it; to name another,
  `appian-dev uuid folders/<process model folder>.yaml` prints one the branch holds.
  Note that **`parentFolderUuid` cannot be changed later**: the GET returns it and the update
  silently discards it, so a model is created in its folder or moved in Appian Designer
- `errorAlertGroupUuid` — the group notified when an instance errors. Required on create, and by
  uuid: the servlet resolves it through `getGroupByUuid` and rejects an unknown one. `appian-dev uuid
  <group name>` prints one; it may be the local id of a group draft this branch has not merged yet.
  `new` and `new -adopt` fill it with the branch's designers' group, and `new -adopt` puts it back
  when a regenerated file drops it. When the spec names a support group for failures, create that
  group and point the alerts at it instead
- at least two `nodes`, since a create refuses fewer

## Process Variables

```yaml
processVariables:
  - name: case
    type: recordType!ACME Case
    isParameter: true
  - name: cancel
    type: Boolean
    isParameter: true
  - name: notes
    type: Text
    multiple: true
```

Each variable:
- `name` — camelCase (`caseRecord`, `isApproved`)
- `type` — the type's **display name**, which is what a checkout writes back: `Text`,
  `Number (Integer)`, `Number (Decimal)`, `Boolean`, `Date`, `Time`, `Date and Time`, `Map`,
  `User`, `Group`, `Document`, `Folder`, `Any Type`, `Encrypted Text`. Lookup is
  case-insensitive and `Integer`/`Decimal` are accepted aliases, so `TEXT` and `BOOLEAN` resolve —
  but **`NUMBER` is not a type** and is refused by name
- `isParameter` (optional) — `true` = can be supplied at start, by a start form, a related action
  or `appian-dev test -input`
- `isRequired` (optional) — callers must provide
- `multiple` (optional) — holds a list. This is a separate fact from the type: a list of text is
  `type: Text` with `multiple: true`

**For a record type**, write the record type by name: `type: recordType!ACME Case`, the record
type's `name` with no quotes. That is how a checkout writes it, and the merge sends the server's
spelling, the record type's uuid in the datatype namespace. A record type that has not been merged
yet works the same way: the merge sends its uuid once it has one. A file keeps the server's spelling,
`'{urn:com:appian:recordtype:datatype}<uuid>'`, only where the branch has two record types of the
name or none; that one is quoted in YAML, since an unquoted scalar beginning with `{` is a flow
mapping.

### Common Variable Patterns

**Record create/update:** `record` (`recordType!<name>`, `isParameter: true`),
`isUpdate` (`Boolean`, `isParameter: true`), `cancel` (`Boolean`, `isParameter: true`)

**Notification:** `recipientUser` (`User`, `isParameter: true`, `isRequired: true`), `messageBody`
(`Text`, `isParameter: true`), `subject` (`Text`, `isParameter: true`)

## Start Forms

`startForm` is **keyed by locale**:

```yaml
startForm:
  en_US:
    interfaceUuid: <interface uuid>    # appian-dev uuid <interface name>; a draft's local-… id works
    inputMap:
      record: record
      isUpdate: isUpdate
      cancel: cancel
```

`inputMap` keys = interface input names (without `ri!`); values = process variable names (without
`pv!`). Start forms map PV names **directly** — no ACPs — because at process start the variables are
in scope.

A start form is optional and most models have none: a model is also started by supplying its
parameters, which is what `appian-dev test -input` and the plugin's `/test` route do.

## Nodes and Flow

### Node Fields

Every node has:
- `id` — unique integer within the model. A checkout's ids start at 0; any distinct integers work
- `type` — the activity-class schema local id (see the table below)
- `name` — display label. Write a scalar; a checkout brings it back as `{en_US: …}` and both read
- `coordinates` — `[x, y]`, **required on every node**. It is the node's centre, on a 28-unit grid
- `connections` — the outgoing edges

### `connections` is a list of objects, and `activityChained` is required

```yaml
connections:
  - targetNodeId: 3
    activityChained: true
```

Both keys are required: `parseConnection` refuses a connection with no `targetNodeId`
("Connection is missing required field 'targetNodeId'") and, naming the target, one with no
`activityChained`. A bare list of ids — `connections: [3]` — is refused on both surfaces, by the
plugin as a non-object array element and by the local reader as
`cannot unmarshal !!int '3' into process.connYAML`.

`activityChained: true` means the target runs in the **same transaction**, which is the difference
between a user seeing the next form immediately and the process pausing.

**Chain only up to the next thing the user sees.** While a chain runs, the person who submitted the
start form or task waits on screen for it, so a chain is for the steps between their submit and
their next form or confirmation: validate, write the record they edited, and show the result.
Background work — an import, a bulk write or delete, a regeneration, notifications — goes on an
**unchained** connection (`activityChained: false`) after that point, or into another model started
**asynchronously**: a Start Process node with `IsSynchronous: 0`, or a Sub-Process with
`isAsynchronous: 1`. A start form chained through a 30-node import, or an import run as a synchronous
subprocess, holds the user at the form until the whole import ends, and long chains also hit the
engine's chaining limit (`lint` reports a chained loop). Locally, `appian-dev test` runs an
asynchronous child inline, to completion, before the parent's next node, and writes its rows (with
`-persist`) — the parent's result line counts only the parent's nodes, and a failing child does not
fail the parent, as on the site. Nor does a child this runtime cannot run: the parent carries on, and the
run says what the child's refused part would have done. Optional per-connection
extras: `label` (the text on the canvas), `overridesAssignment`, `synchronizeData`, and
`fromAnchor`/`toAnchor` (0–4, the face the flow is pinned to; omit them and the modeler routes the
line itself).

An End Event's `connections` must be `[]`.

### What the site refuses of a model's structure

The site refuses a write that breaks any of these, and `appian-dev check` reports each before a merge:

- Every `targetNodeId` and `defaultPath` names a node of this model, and no node connects to itself;
  every node has its own `id` (`node-reference`, `duplicate-node-id`).
- In a model with `lanes`, every node has a `lane` index into them; in one without, none does
  (`lane-index`).
- A gateway has an outgoing flow. An OR or XOR gateway with two or more needs `decision.conditions`,
  and each condition's `targetNodeId` and the `defaultPath` must be nodes the gateway has a
  connection to (`gateway-flows`).
- At most one start event, and nothing flows into it; at least one end event, each reached by a flow
  and with no flow out (`start-end-events`).
- A task names its assignees one way: `assignToUsers`, `assignToGroups` or an `assignTo` expression
  (`assignment-forms`).
- An input's `saveInto` is a variable's bare name, not `=pv!x`; a custom output has both an
  `expression` and a `saveInto` (`save-into-expression`, `custom-output`).
- A process variable's name does not begin with `_`, and no two differ only in case (`variable-name`).
- Every `pv!x` a node or the `runtimeName` reads, and every `saveInto`, names a variable the model
  declares (`undeclared-variable`). An `ac!x` must name one of its node's own inputs or outputs
  (`undeclared-node-input`): the site saves an unknown one, and it is null when the node runs.
- A Subprocess's inputs are its child model's parameters and its outputs the child's variables; a
  Start Process's `customInputs` are the child's parameters; a Call Integration's inputs are its
  integration's, and its outputs `Success`, `Result`, `Error` and `ConnectedSystem` — all case aside
  (`node-mapping`), judged when the branch or a supporting copy holds the model or integration. A
  misnamed Start Process parameter is not refused by the site: the child just starts without it.
- What those nodes and a form's `inputMap` pass must also cast to the receiving type
  (`value-type`): the site saves any value, and the node fails, or the form opens with the input
  null, when it runs. A record of one record type does not cast to another unless every field
  matches by name and type; a record never casts to a number, Boolean or date; text or a number
  never casts to a record. A node's own input type is cast to first, so passing through an input
  typed `Map` is not the same as passing the record. Write Records' `Records` must be records, and
  with `CaptureEvents` on, an event is written only for records of its `RecordType`.

And against the node type's own schema, as the branch's site reports it (`node-type-schema`):

- Every name under `data.inputs` and `data.outputs` is one of the type's inputs or outputs — a
  parameter of your own goes under `customInputs` or `customOutputs` — and no custom input reuses one
  of the type's names. A name the site itself last returned for the node is left alone; so are
  Subprocess, Start Process, Write Records and Call Integration, whose parameters come from what
  they reference.
- An input the schema marks `needsValue` has a value or an expression. `required` alone doesn't mean
  that: a default or a hidden input meets it — so an unattended node's non-nullable input with a
  default (Send E-Mail's Priority, IsHTML) can be left out, and one without (its From) cannot.
- A new node says `assignment.attended`, and says what its type allows: `true` where a person must
  act on it, `false` where it runs on its own.

`check` reads the schemas from the site's inventory, or offline from the branch's
`.devmcp/node-types.txt`, which a checkout writes. Offline it judges empty inputs but cannot say a name
is unknown, so a node naming an input the list lacks is "not checked [node-type-schema]"; so is every
node when neither source has the schemas. `appian-dev env -refresh` reads them again.

### Common Schema IDs

Corpus frequency across the checked out applications, for a sense of what a real model is made of.

| Schema ID | Name | Purpose | Nodes |
|---|---|---|---|
| `core.0` | Start Event | Entry point (exactly one) | 352 |
| `core.1` | End Event | Termination (`connections: []`) | 420 |
| `core.2` / `core.3` | AND / OR Gateway | Parallel split-join, inclusive branch | 16 / 28 |
| `core.4` | XOR Gateway | Conditional branching | 457 |
| `internal.16` | Script Task | Compute values, assign variables | 433 |
| `internal.17` | User Input Task | Present a form, collect input | 29 |
| `internal.38` | Sub-Process | Run another model; waits for it unless `isAsynchronous: 1` | 39 |
| `internal3.write_records_to_source_23r3` | Write Records | Write rows to a record type | 308 |
| `internal3.delete_records_from_source_23r4` | Delete Records and Related Records | Delete rows (the site's "Delete Records", `internal3.delete_records_from_source`, is its deprecated predecessor) | 59 |
| `internal3.sendemail3` | Send E-Mail | Send email | 19 |
| `internal3.integration` | Call Integration | Invoke an integration | 12 |
| `appian.system.smart-services.start-process-4` | Start Process | Start another model; `IsSynchronous: 0` does not wait — background work | 240 |
| `appian.system.smart-services.start-process-6` | Start Process | The current version on 26.9 (26.6's is `-5`): `-4`'s inputs plus a required Boolean `ChainIntoChild` | — |

Counted over 2,559 nodes in 352 models, which is 60 distinct types in all — the twelve above are
nine tenths of them, and the tail is document, PDF and AI-skill services.

Every Start Process version takes its child's parameters as `customInputs` and is checked the same way. In
a new node, use the version the branch's site lists (`grep start-process .devmcp/node-types.txt`). `-6`'s
`ChainIntoChild` chains the user who started the parent into the child; the platform reads it only on
autoscaled sites. The local runtime runs the child either way but does not model that hand-off: when
`ChainIntoChild` is on, or computed, the run reports it as an approximation, so test the chained screen on
the site.

An AND gateway carries **no `decision`** — a join has nothing to decide. XOR and OR do.

### Discovering Node Type Schemas

`.devmcp/node-types.txt` lists every node type the branch's site offers, with each one's inputs and
outputs; `grep <type> .devmcp/node-types.txt` or `appian-dev env -describe <type>` reads one (see
[Schema-defined inputs pattern](#schema-defined-inputs-pattern-assignment--datainputs)).

Discover the exact input names before configuring an unfamiliar type. The names are the contract:
the activity reads its inputs **by name**, and the local runtime refuses a Write Records node that
declares an input it has not measured rather than guessing what it does.

## Custom Inputs and Outputs

These apply to every node type that uses `data.customInputs`, `data.customOutputs` or
`data.outputs`.

**Expression prefix (`=`):** the `expression` field needs the `=` prefix to be evaluated.
- ✅ `expression: =pv!status` → evaluates the process variable
- ❌ `expression: pv!status` → the literal text "pv!status"

**`expression` vs `value`:** an input holds one or the other. `expression` is evaluated; `value` is
the literal the designer typed. A boolean flag is written as `value: 0` / `value: 1` by every node
in the corpus. The local runtime reads only the `expression` form for most inputs, so prefer it.

**`saveInto`** is where a value goes after the node completes. Either spelling is accepted — a bare
process-variable name (`status`, which is what 365 of the corpus's targets are) or the qualified
`pv!status` (21 of them). What is **not** run locally is a field path (`pv!case[…]`, 91 targets) or
an `&` append (9), so a model relying on either is reported `not run` rather than failed.

Use `saveInto` on a customInput whose value the user modifies and that must flow back; a read-only
input needs only `expression`.

**`required`** is `false` when absent, as a data input the Designer adds starts out. Set
`required: true` only on an input the task must not complete without: the site refuses a task form
submission whose required input evaluates to null (`Missing required value for "ac!<name>"`), even
though the input has an expression.

**`inputMap` on forms:** keys are always interface input names (without `ri!`). Values depend on
context:
- Start forms: PV names (without `pv!`)
- Task forms: ACP names (from `customInputs`)
- Existing models may use an expression as a value (`requestId: =pv!requestId`) — valid, but prefer
  the ACP pattern for new nodes

`appian-dev check` verifies both. `form-input-key`: a key the interface does not declare (exact
case), which the site refuses at merge. `form-input-value`: a bare value that is not one of the
model's PVs (start form; the site refuses it at merge) or the node's `customInputs` (task form; the
site saves it and the input arrives null, with no error). Keys are judged only when the interface is
in the branch and `=` expressions are left to the expression checks. A bad mapping the site already
holds is reported only once you edit the model: the merge then re-sends every form and is refused.

## Node Configuration Patterns

Four patterns, and the one to get right first is the script task's: it is the commonest activity in
the corpus and the wrong key makes the node silently unrunnable.

### Gateway pattern: `decision`

XOR (`core.4`) and OR (`core.3`) branch through `decision`. Conditions are evaluated **in file
order** and the first true one wins.

```yaml
- id: 3
  type: core.4
  name: Was Cancelled?
  coordinates: [450, 200]
  connections:
    - targetNodeId: 4
      activityChained: true
    - targetNodeId: 5
      activityChained: true
  decision:
    conditions:
      - expression: =pv!cancel
        targetNodeId: 5
        label: Cancelled
    defaultPath: 4
```

`defaultPath: -1` is how a gateway spells "no fall-through branch", and it is legal — 7 gateways in
the corpus do it. A gateway needs no `assignment`.

**A gateway with several incoming flows routes its first arrival only.** Every later arrival is held at
the gateway for good: the process never completes, and nothing reports it — the run just stays active.
So never loop back **into** a gateway, and never let two branches of an AND split meet at one; bring
the second flow into an activity before the gateway instead. A loop goes back to the activity the gateway
follows:

```
Start(1) → Script "Increment"(2) → XOR "Again?"(3) → End(4)
                    ↑                      │
                    └──────────────────────┘  (the back-edge targets 2, not 3)
```

Branches that merge exclusively — only one of them ever runs — may enter one gateway. Measured on a
site, and `appian-dev check` refuses the two held shapes (`decision-second-arrival`); the local run
stalls at the gateway, naming it.

### Unattended activity pattern: `assignment` + `data.customOutputs`

A Script Task (`internal.16`) declares **no schema inputs or outputs at all** — 0 of either across
all 433 in the corpus — and does its work through `customInputs` and `customOutputs`:

```yaml
- id: 2
  type: internal.16
  name: Set Defaults
  coordinates: [250, 200]
  connections:
    - targetNodeId: 3
      activityChained: true
  assignment:
    attended: false
  data:
    customOutputs:
      - expression: =cons!ACME_STATUS_OPEN_ID
        saveInto: pv!statusId
      - expression: =today()
        saveInto: pv!createdDate
```

**`data.outputs` is the wrong key here.** All 505 script-task outputs in the corpus are
`customOutputs` and not one of the 433 nodes declares a `data.inputs` or a `data.outputs` at all;
the local runtime refuses a script task that declares anything in the non-custom lists, because that
shape has never been measured, and the refusal reports the node `not run` rather than failing it. A
`customOutput` carries **no `name`** (all 722 in the corpus have none) and needs both an `expression`
and a `saveInto`.

**A node's outputs read the variables as they were when the node started**, not as the outputs before
them left them: a second output reading `pv!x` gets `pv!x`'s value from before the node, even when the
first output of the same node sets `pv!x`. Measured on a site, and the local runtime does the same. To
use a value an output computes, compute it once in a `customInput` (below) and read `ac!<name>` in each
output, or split the work into two nodes.

`customInputs` on a script task are optional and are how you name an intermediate value: each is
evaluated, cast to its declared `type`, and bound as `ac!<name>` for the node's **outputs**.

**An input cannot read another input.** Inside a custom input, every sibling's `ac!<name>` is null on
the site, whichever is declared first, and the run carries on without an error. So
`original: =rule!getRow(pv!id)` followed by `records: =a!update(ac!original, …)` updates a null and
saves nothing. Measured on a site; the local runtime does the same, and `check` refuses it
(`input-reads-sibling-input`). Repeat the expression in the input that needs it, or compute the value
in an earlier node and read it as `pv!`.

```yaml
  data:
    customInputs:
      - name: dueDate
        type: Date
        expression: =today() + 14
    customOutputs:
      - expression: =ac!dueDate
        saveInto: pv!dueDate
```

### Attended activity pattern: `assignment` + `data.customInputs` + `forms`

A User Input Task (`internal.17`) bridges process variables into the form through ACPs
(`customInputs`) and wires the ACPs to interface inputs through `forms.inputMap`. Note `forms` is
locale-keyed, exactly like `startForm`.

```yaml
- id: 2
  type: internal.17
  name: Approval Task
  coordinates: [250, 200]
  connections:
    - targetNodeId: 3
      activityChained: true
  assignment:
    attended: true
    assignTo: pp!initiator
  data:
    customInputs:
      - name: requestId
        expression: =pv!requestId
      - name: decision
        expression: =pv!decision
        saveInto: pv!decision
      - name: comment
        expression: =pv!comment
        saveInto: pv!comment
  forms:
    en_US:
      interfaceUuid: <interface uuid>
      inputMap:
        requestId: requestId
        decision: decision
        comment: comment
```

**Always use ACPs for attended tasks** — consistent, extensible (add `saveInto` later without
restructuring), and what the Designer UI produces.

`assignment` is present on **all 1,278** activity nodes in the corpus and on 1 of the 1,281 events
and gateways, so treat it as required on an activity and omit it elsewhere. `attended` is the
load-bearing bit; `assignTo` is a scalar
(`pp!initiator` or `=pp!initiator`), never a list. A node in a lane may set `overrideLane: true` to
disagree with the lane's own attendedness.

`runAs` is **whose rights an unattended node's smart service uses**: `INITIATOR` (whoever started the
process; the default) or `DESIGNER` (the model's designer, `pp!designer` — its last saver, so after a
merge the merging account). It is the node's own only with `overrideLane: true` or no lane, and
otherwise its lane's. It decides, for example, whether the node may start a child process or write into
a folder, so a model any user starts, with a node running as `INITIATOR`, needs each of them to hold
that right. Locally it decides only whose permission to start a child is checked; everything else in a
run is evaluated as the run's own user.

### Schema-defined inputs pattern: `assignment` + `data.inputs`

**Any node type's inputs and outputs:** `grep <type> .devmcp/node-types.txt` — every input with its
type, whether it is a list and whether it is required, and every output, as the site itself declares
them — or `appian-dev env -describe <type>` (the localId, or the display name, `"Send E-Mail"`). Read
it before writing a node of a type this page does not show: the names are case-sensitive and a
guessed one is refused.

Write Records (`internal3.write_records_to_source_23r3`) takes inputs the activity class declares.
Across 308 corpus nodes the declared set is `Records`, `RecordType`, `CaptureEvents` and
`PauseOnError`, with outputs `RecordsUpdated`, `ErrorOccurred` and `Error`.

```yaml
- id: 4
  type: internal3.write_records_to_source_23r3
  name: Write Case
  coordinates: [650, 200]
  connections:
    - targetNodeId: 5
      activityChained: true
  assignment:
    attended: false
  data:
    inputs:
      - name: Records
        expression: ={pv!case}
      - name: RecordType
        expression: ='recordType!ACME Case'
    outputs:
      - name: RecordsUpdated
        saveInto: pv!case
```

- `Records` is the only input that has to be there, and it must be an **expression**: all 308 nodes
  carry one, and the runtime does not read a literal `value:` for it. The braces make a list, which
  is what the activity wants even for one row
- `RecordType` names the base record type and matters only when events are captured; 68 of the 308
  nodes leave it empty
- `CaptureEvents` and `PauseOnError` are optional, and absent is a real default rather than an
  error: no `CaptureEvents` means **false** and no `PauseOnError` means **true**, both read off the
  platform's own `MutateRecordsOnSourceActivityBase`. Written out they take a literal (`value: 0` or
  `value: 1`) and **never an expression** — all 612 in the corpus are literals — so a flag that has
  to be computed belongs in a script task before the node, not in the flag
- `PauseOnError: 0` is how a model acts on a failed write. Instead of pausing, the node sets
  `ErrorOccurred` true and `Error` to the message, and the flow carries on. Map both to pvs and put a
  gateway after the node, whose failure branch sets the status and then tells a person (a Send E-Mail
  or task to the support group): `build-playbook.md` → *Process models* has the verified pattern. A pv
  nothing reads routes nothing, and `lint` reports it (`unreadErrorOutput`). Delete Records has the same
  outputs and the same flag
- `CaptureEvents: 1` needs record events configured on the `RecordType` (its file says
  `hasRecordEvents: true`). The site refuses the whole model otherwise ("No record events
  configuration found"), and `check` says so (`write-records-events`). Events are configured in the
  record type designer, and no file edit sets them up
- an output carries a `saveInto` and no `expression`. The expression is null on all 2,140
  schema-declared outputs in the corpus, and the runtime refuses one that has both

**There is no `Version` input on a Write Records node.** Every `Version` in the corpus is on a
Delete Records node — all 59 of them, 57 at the literal 6 and 2 at 4 — and that is where the input
belongs. The two nodes' input names overlap enough that this is an easy transcription to make and a
hard one to notice.

## Flow Patterns

**Linear** (Start → Task → End):
```
Start(1) → Script(2) → End(3)
```

**Start form with write** (Start → Write → End):
When `startForm` is configured, the form is presented at process initiation and populates process
variables directly. The process is unattended after that — no User Input Task needed.
```
Start(1) → WriteRecords(2) → End(3)
```

**Start form with cancel** (Start → XOR → Write/End):
```
Start(1) → XOR(2) → WriteRecords(3) → End(4)
                  → End(4)  [cancel path]
```

**Mid-process form** (attended task within a running process):
```
Start(1) → Script(2) → UserInput(3) → WriteRecords(4) → End(5)
```

### Send E-Mail (`internal3.sendemail3`)

The inputs as real applications write them — `env -describe internal3.sendemail3` lists all 18:

```yaml
  assignment:
    attended: false
  data:
    inputs:
      - name: From
        value: customSenderOption_appian_internal   # "a custom sender", whose address is the next input
      - name: FromEmailValue
        expression: =cons!ACME_NOTIFICATIONS_ADDRESS
      - name: To
        expression: ={pp!initiator}                  # users, groups or addresses; a list
      - name: Subject
        expression: ="Your request was received"
      - name: BodyHTML
        expression: =concat("<p>Request ", pv!requestId, " is in review.</p>")   # a call: see below
      - name: Priority
        value: 3                                     # 1 high, 3 normal, 5 low; required
      - name: IsHTML
        value: 1                                     # required, but never read — see below
```

- **`From` is required** and is a sender OPTION, not an address: `customSenderOption_appian_internal`
  with the address in `FromEmailValue` is what 13 of 19 nodes in the stored applications write.
- **Build `BodyHTML` with a function call** — `concat(…)`, `a!richText…` or a rule — not `&` alone: on
  plugins before DMPD-273 a body expression with no `(` in it fails the save with a 500 ("begin 0, end -1,
  length N", N the expression's length), and the model may be saved but not published.
- **The body is `BodyHTML` unless `BodyTemplate` names a document.** With a template, its file is the
  body and its `###key###` tokens are filled from `customInputs` named `ae-key-<key>`. `IsHTML` is
  never read: html or plain text follows the template's extension, and no template means html.
  The match is exact, case and all, and a token no input fills is sent as written (`###caseId###`
  in the recipient's mail); `appian-dev check` refuses one (`email-placeholder`) when the template's
  bytes are in the branch's `document-content/` and no `RuntimeBodyTemplate` replaces it.
- `Priority` must be set; a null one fails the node.
- A To, Cc and Bcc that all resolve to nobody fails the node, and sets none of its outputs.
- **`appian-dev test` shows what the node composed** — recipients, subject, the body's links — under
  the run's line (nothing is sent), and a stored case asserts it with `emails:` (`to:`, and `subject:`
  / `body:` as "contains"). Assert the link a recipient will click, so a site-root link fails the case.

**Links in an email: build them, never write the address.** Not in a constant, not in a rule, not in
the body, and not by slicing one URL to make another — the host and the site's address differ per
environment, and `lint` reports the branch's own host or site path written as text
(`hardCodedSiteAddress`). A record deep link and a site page link:

```yaml
      - name: BodyHTML
        expression: |-
          =concat(
            "<p>Case ", pv!case['recordType!ACME Case.fields.id'], " needs your review.</p>",
            "<p><a href=""",
            a!urlForRecord(
              recordType: 'recordType!ACME Case',
              identifier: pv!case['recordType!ACME Case.fields.id'],
              targetLocation: 'site!ACME Case Site.pages.cases'
            ),
            """>Open the case</a> · <a href=""",
            a!urlForSite(sitePage: 'site!ACME Case Site.pages.my-tasks'),
            """>Your tasks</a></p>"
          )
```

- The `site!` reference is **single-quoted** and names the site exactly as its file's `name:` reads,
  spaces and all; the page after `.pages.` is its `webAddressIdentifier`. Unquoted, a name with spaces
  does not parse. A miss lists the branch's sites and the spelling.
- `""` inside a string is one `"`. Use a `|-` block for the expression, since `: ` in a plain YAML
  value is a mapping.
- `a!urlForRecord` opens the record's summary view (`view:` picks another) under that site page; link
  the record, not the site root or Tempo, when the email is about one record.
- Both answer the environment's own address when the process runs, so the link is right wherever the
  application is deployed. Locally they answer with the checkout's source environment's host: check
  one with `appian-dev eval "a!urlForSite(sitePage: 'site!ACME Case Site.pages.my-tasks')"`.
- `a!urlForSite`'s `urlParameters` is not run locally; pass a record's id with `a!urlForRecord`.
- A link to a page of a site this branch is creating makes a merge ring: the site waits on its page's
  interface, and through a record action on this process. Merge them together: the merge creates the site
  without the page that waits, writes the process or rule with the link as you wrote it, then adds the page,
  in one call (`branch-basics.md`). The link must name a page that does not wait on the ring.

### A document from a template: Generate HTML, Docx, PDF

A Word, PDF or HTML document built from the application's data is a **template-merge node**:
`internal.htmltemplatemerge601` (Generate HTML), `internal.docxtemplatemerge` (Generate Docx),
`internal.pdftemplatemerge601` (Generate PDF), and the text, ODT and PPTX ones beside them —
`grep templatemerge .devmcp/node-types.txt` lists the site's, with their inputs. All are unattended only.

- `BodyTemplate` is a **document** in the branch (`supporting-objects.md` → *Documents*), and the new
  document takes its extension. `CreateNewDoc: true` with `NewDocName`, `NewDocDesc` and `SaveInFolder`
  makes a new document; `false` with `DocToReplace` adds a version to one. Save the `NewDocument` output
  into a Document variable.
- An HTML or text template's `###key###` tokens are filled from `customInputs` named `ae-key-<key>`, by
  the same plain text replace as Send E-Mail's template, exact match and all. So an HTML document is
  easiest to build as one `###body###` token, filled by a rule.
- The node's `runAs` user needs write access to `SaveInFolder`, or the node fails.
- **Locally, a text or HTML merge runs for real** (any template the platform merges as text: txt, html,
  htm): the template's bytes, from the branch's `document-content/`, have their `###key###` tokens
  replaced, with the platform's quirks — a key with no input is left as written, and an empty value
  removes its token and leaves the token right after it unrecognised. The new document is written with
  `NewDocName`, `NewDocDesc`, `SaveInFolder` and the template's extension, and `NewDocument` is its id, so a
  `test` can assert on its bytes. A blank name or a missing folder fails with the activity's own sentence,
  and a new version (`CreateNewDoc: false`) is refused locally.
- **PDF, Docx, ODT and PPTX templates are answered from `smart-service-mocks.yaml`**, keyed by the node's
  type, with `returns: NewDocument: …`; nothing is written. With no entry the node refuses and names the
  entry to write.

### Scheduled and timed work

**A process cannot be STARTED on a schedule through this toolchain.** A start event with a timer
("every weekday at 7:00") has to be configured in the process modeler: the API reads a recurrence
and preserves one, but writes none — the same is true of DevMCP. Do not look for a way to write one.

What does work, and is how a daily job is built here: **a loop that waits at a timer.** Start it once
and it runs for good, doing its work and then waiting for the next run.

```yaml
nodes:
  - {id: 1, type: core.0, name: Start, connections: [{targetNodeId: 3, activityChained: false}]}
  - id: 3
    type: internal.16                       # Script Task: work out what is due, save it to a pv
    name: Find Due Reminders
    connections: [{targetNodeId: 4, activityChained: false}]
  # … the nodes that send the reminders, ending in a connection to the timer …
  - id: 9
    type: event.timer
    name: Wait For Next Run
    data:
      inputs:
        - name: delayUntil                  # an expression for the next run's date and time
          expression: =rule!ACME_NextRunTime()
    connections: [{targetNodeId: 3, activityChained: false}]   # back to the work
```

- A timer takes `delayUntil` (an expression giving the moment), or `delayFor` with `delayUnit`
  (`MINUTES`, `HOURS`, `DAYS`, …), or the `delay<Unit>` inputs summed — `env -describe event.timer`
  lists them. One timer node is one wait; the loop is what makes it repeat.
- **`appian-dev test` runs a timer locally by firing it as soon as the flow reaches it**, so a model
  that waits and then works runs to its end, and a loop runs one full pass of its work and stops when
  it comes back round to the timer — reported as a pass. The site's copy of the same loop really is
  waiting, so `-on both` reports the two differently on purpose.
- Start the real loop once, on the site, after merging. A parameter that skips the wait (`forceMode`,
  say) is still worth having for a person who wants a run now rather than at the next timer.

**A deadline on a task is an escalation**, set on the attended node itself — notify, reassign or
change priority after a delay, written in the same delay keys as a timer:

```yaml
    escalations:
      - type: NOTIFY
        name: Overdue Reminder
        delay: {delayFor: 3, delayUnit: DAYS}
        recipients: [{type: EXPRESSION, value: "=pp!initiator"}]
        subject: Assessment overdue
        message: Your assessment is three days overdue.
```

**A task's deadline, its reminder and its timeout path are three keys on the node**, and the file holds
and merges all three. `deadline` only marks the task overdue (`RELATIVE` with `time` and `units`, or
`ABSOLUTE` with a `time` expression giving the moment); it does not move the flow. `exceptionFlow` does:
when its timer fires the task is cancelled and the flow goes to `targetNodeId`, a node in this file like
any connection's target. Its delay takes the same keys as a timer.

```yaml
  - id: 1
    type: internal.17
    name: Review Upload
    coordinates: [308, 112]
    connections:
      - targetNodeId: 2
        activityChained: false
    assignment:
      attended: true
      assignTo: pp!initiator
    forms:
      en_US:
        interfaceUuid: <form interface uuid>
        inputMap: {cancel: cancel}
    data:
      customInputs:
        - name: cancel
          type: Boolean
          expression: =pv!cancel
          saveInto: pv!cancel
    deadline:
      type: RELATIVE
      time: "2"
      units: DAYS
    escalations:
      - type: NOTIFY
        name: Review Reminder
        delay: {delayFor: 1, delayUnit: DAYS}
        recipients: [{type: EXPRESSION, value: "=pp!initiator"}]
        subject: An upload is waiting for your review
        message: The upload has been waiting a day.
    exceptionFlow:
      targetNodeId: 3                 # e.g. a Script Task that records the timeout, then an End
      delay: {delayFor: 3, delayUnit: DAYS}
```

- `check` counts the exception flow as a flow into its target, so a node only it reaches is not
  reported unreachable.
- **None of the three fires in a local run**: nothing here advances a clock, so `appian-dev test`
  stops at the task as it would without them (a stored case answers it), and says so for the
  escalation. Watch them on the site.
- An exception flow configured in the designer on a rule or a message, rather than a timer, reads back
  as `exceptionFlow: {targetNodeId: N, unsupported: true}`. Leave it exactly as read and the merge keeps
  it; it cannot be changed from the file. A start node's triggers (a timed start, a start on a rule or
  message) are not in the file at all, and a merge that rewrites the graph resets them.

### Canvas Layout

- Left to right for the main flow
- Start at `[112, 112]` — the modeler's grid is 28 units, so multiples of 28 land on it
- ~200 units of horizontal spacing
- XOR branches: offset vertically (upper `y=28`, lower `y=196`)

Coordinates are the node's **centre**, and the modeler draws an activity 60 × 40, an event 28 × 28
and a gateway 34 × 34.

## Complete Example: Form → Cancel Check → Write

```yaml
name: ACME Create Case
description: Creates a case record from the submitted form
errorAlertGroupUuid: <administrators group uuid>
processVariables:
  - name: case
    type: recordType!<record type name>
    isParameter: true
  - name: cancel
    type: Boolean
    isParameter: true
startForm:
  en_US:
    interfaceUuid: <form interface uuid>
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
    name: Was Cancelled?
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
        - name: RecordType
          expression: ='recordType!ACME Case'
      outputs:
        - name: RecordsUpdated
          saveInto: pv!case

  - id: 3
    type: core.1
    name: End
    coordinates: [700, 112]
    connections: []
```

## Running a Model Locally

A model runs against the files on disk, with no server, no session and no password. **Keep every
run you rely on as a stored case** (next section): an ad hoc run proves something once, and a
stored case proves it again after every change, in every `appian-dev test`.

### Stored cases: `data/process-params/<model file>.yaml`

Each `scenarios:` entry is one case — the start parameters, answers for the tasks the model stops
at, and what the run must have done. The file is named for the model's FILE, so the cases of
the model in process-models/ACME_Review_Case.yaml are `data/process-params/ACME_Review_Case.yaml`:

```yaml
scenarios:
  - name: approve
    parameters:                       # literal, or =expression (a record, a list)
      caseId: 7
    tasks:                            # one answer per task the run stops at, in order
      - task: Review                  # the User Input Task node's name
        answers: {decision: Approved, notes: Looks fine}   # its parameters (ac! names)
    asserts:
      - expression: pv!status = "Approved"
    reaches: [Approved]               # node names it must visit (an End node = its path)
    writes:                           # rows written, by FIELD NAME; Appian's = per field
      - recordType: ACME Case
        fields: {id: 7, statusId: 4}
        count: 1                      # exactly; omit for "at least one"; 0 for none
    deletes:                          # rows deleted: identifiers and/or FIELD NAMEs (the row as
      - recordType: ACME Case Draft   #   it stood when it went); a cascade's rows count too
        fields: {caseId: 7}
        count: 1
    emails:                           # messages composed: to, subject/body "contains"
      - to: owner@example.com
        subject: approved
        body: /suite/sites/acme/page/cases/   # catches a hard-coded site root
  - name: reject
    parameters: {caseId: 7}
    tasks:
      - task: Review
        answers: {decision: Rejected}
    reaches: [Rejected]
    writes:
      - recordType: ACME Case
        count: 0
```

```bash
appian-dev test                                   # every case, with the rules' cases
appian-dev test process-models/ACME_Review_Case.yaml        # this model's cases
appian-dev test -case reject process-models/ACME_Review_Case.yaml
```

```
process-models/ACME_Review_Case.yaml: pass "approve" (1 of 2): 7 nodes ran; 5 claims held
  email from "Notify Owner" (node 6), composed and not sent: to owner@example.com; subject "Case 7 approved"; links: https://…/page/cases/7
process-models/ACME_Review_Case.yaml: fail "reject" (2 of 2): 5 nodes ran — 1 of 2 claims did not hold: writes[1] (ACME Case): expected exactly 0 rows of any value, and the run wrote 1 — …
```

- **Each case starts from the world's pristine rows** and keeps nothing it writes, so cases cannot
  change each other's data and `-persist` is refused over them. `-scenario` picks the world;
  `requires:` (expressions over the rows) makes a case *not run*, not *fail*, when its data is absent.
- **Task answers are the node's parameters**, read like start parameters (a literal against the
  parameter's type, or `=expression`, which can read `pv!`). The form is not rendered, so its
  validations do not run — test the form itself with `sail`. A run that stops at a task with no
  answer left is checked as far as it got, or is *not run* if the case claims nothing.
- **A node that FAILED with `PauseOnError: 0` fails the case** unless `failedNodes: [<node name>]`
  says the case is testing that error route — then it fails if that node did *not* fail.
- **A loop through a timer goes round once** and stops when it is back at the timer, which passes.
  `timerFires: <n>` on a scenario fires each timer n times first, so a retry or a job whose later passes
  differ runs those passes. Every pass reads the run's one start time, so a loop that ends on a count is
  exercised and one that ends when a time has passed is not.
- `user:` on a scenario starts that case as another account. `appian-dev check` refuses a key
  nothing reads (`assert:` for `asserts:`) and an entry that claims nothing.
- **A user the role map does not let start the model is asserted with `refused: true`**: a scenario
  of only `name:`, `user:` and `refused: true` passes exactly when security.yaml gives that user no
  starting role, and fails when it does. Without it the case errors with "<user> may not start this
  process" — that error is the claim to add, not a case to delete.
- **Never delete or weaken a failing case to make a count pass.** A failing case is a finding: fix
  the model, or, if the case is wrong, correct its claim and say why in DECISIONS.md. "N passed"
  over a file with the inconvenient cases removed reports a test that no longer exists.
- A model with no case file is counted with the objects that have no case, naming the file to write.

### Ad hoc runs

Naming a model with no case file runs it once from its start node; `-adhoc` or `-input` does the
same for a model that has cases. Use it to explore — and when a run is right, add `-save-case
<name>` to append it to the case file: its inputs, the End node (or task) it reached, a row count
per record type it wrote or deleted from, and each e-mail's recipient and subject. Then add the
field values and task answers the spec asks for:

```bash
appian-dev test process-models/ACME_Create_Case.yaml
appian-dev test -input title='Server down' -input priorityId=2 \
  process-models/ACME_Create_Case.yaml
appian-dev test -save-case "server down" -input title='Server down' -input priorityId=2 \
  process-models/ACME_Create_Case.yaml
```

- **`-input` names process variables**, not interface inputs, and the start form is not involved —
  you are handing the model the values a start form would have collected. Values are literals
  (`priorityId=2`, not `priorityId="2"`) and are read against the variable's declared type, so a
  name the model does not declare **refuses the run** rather than being silently dropped.
- **Naming a model with no case file is the whole command**: the model is run. Once it has cases,
  naming it runs them, and `-adhoc` (or any `-input`) is what runs it once instead.
- **A record-typed parameter needs the expression form**, written with a leading `=`. This is the
  common case, not an edge one: a start form usually collects one record and hands it to the Write
  Records node, and no literal spells a record. Left unset it is a **null row**, which that node
  refuses rather than storing nothing — so an unset parameter looks like a runtime gap when it is
  actually a missing input.

  The record type's own name is a **constructor**, and its fields are the keys. Write it in a
  file — the expression carries both quote characters, and `-input-file` is the form that does not
  make you escape them:

  ```bash
  appian-dev test -input-file inputs.yaml process-models/ACME_Create_Case.yaml
  ```

  ```yaml
  # inputs.yaml
  case: |-
    ='recordType!ACME Case'(
      'recordType!ACME Case.fields.title': "Server down",
      'recordType!ACME Case.fields.issueTypeId': 1)
  ```

  ```
  pass ad hoc: the process completed: 4 nodes ran
  ```

  A value is the text you wrote — `02142` stays `02142` and nothing is converted on this side — and
  a `|-` block carries the newlines and both quote characters untouched. A name given both in the
  file and with `-input` is refused rather than one of them silently winning.

  Two things about the expression itself. It begins with `=`, and a key must be a **field
  reference** and not a bare field name: `'recordType!ACME Case'(title: "x")` is refused with "Keys
  must be record field references or record relationship references".

  The same thing on one command line is what `-input-file` exists to avoid — the whole `-input`
  value is in single quotes, so each `'recordType!…'` inside it is spelled `'"'"'…'"'"'`, and the
  doubled `==` is not a typo (the first is the flag's `name=value` separator, the second begins the
  expression):

  ```bash
  appian-dev test -input 'case=='"'"'recordType!ACME Case'"'"'(
      '"'"'recordType!ACME Case.fields.title'"'"': "Server down",
      '"'"'recordType!ACME Case.fields.issueTypeId'"'"': 1)' \
    process-models/ACME_Create_Case.yaml
  ```

  The uuid-qualified spelling works too — `#"urn:appian:record-type:v1:<rtUuid>"(#"urn:appian:record-field:v1:<rtUuid>/<fieldUuid>": …)`
  — and is what to reach for outside a branch, where no name resolves. Inside one, prefer the name:
  it needs no uuids at all and it resolves against a record type **nobody has merged yet**, which is
  the greenfield case the uuid form cannot express.

  The `=` form is local only. `-on remote` takes literals, because there the server does the binding —
  and a run with a remote half (`-on remote`, `-on both`, or a web API that switches the run there)
  **refuses** an `=` value rather than send the expression as text. To test a record-typed input on a
  server, run the object that builds the record there instead, e.g. an interface fed by its own rule.

  A bare reference is refused the same way: `-input file=cons!X` would reach the server as the text
  `cons!X`, which a Document input casts to a document that does not exist. Pass the value instead —
  `appian-dev eval -on remote 'cons!X'` prints what the constant holds — or have the model read the
  constant itself (a Script Task saving `=cons!X` into the variable).

### The pattern that exercises a real role: query a row, change it, hand it in

The constructor is the way in when the table is empty. Once there are rows, the closer analogue of
what actually happens is to **pull one, change exactly the fields the form changes, and pass it** —
which is what a related action or a task form does, and the only way to reach that code without a
renderable form:

```bash
appian-dev test -input-file review.yaml process-models/ACME_Review_Case.yaml
```

```yaml
# review.yaml
cancel: false
case: |-
  =a!update(
    index(a!queryRecordType(recordType: 'recordType!ACME Case',
      filters: a!queryFilter(field: 'recordType!ACME Case.fields.id',
        operator: "=", value: 7),
      pagingInfo: a!pagingInfo(1, 1)).data, 1, null),
    {'recordType!ACME Case.fields.statusId',
     'recordType!ACME Case.fields.reviewNotes'},
    {4, "Rebuilt and re-scanned clean."})
```

```
pass ad hoc: the process completed: 5 nodes ran
```

One command proves the read, the write and the fields in between, and — run again with `cancel: true`
in the file — that the XOR branch runs fewer nodes and writes nothing. Move `cancel` out to
`-input cancel=true` if you prefer, but do not write it both ways: a name given in the file and on
the command line is refused rather than one of them silently winning. Iterating needs no flag for
this: a run's writes are kept in memory, so a repeated run reads the same starting rows every time
rather than its own output.

### Verdicts

An ad hoc run that reaches an End node **passes** — but one that ran past a node that FAILED
(`PauseOnError: 0`) is counted apart in the summary (`1 pass ran past a node that failed`): read
that as a bug until a stored case says the failure is expected. Running out of flow with no End
node reached **fails** — usually an XOR whose conditions have a gap and no `defaultPath`. A model
that stops for a person is **not run** ad hoc; a stored case's `tasks:` answers it. A node this
runtime cannot execute yet, or one whose data tab holds a shape nothing has measured, is **not
run** too, never a failure: that is a gap in local coverage, not a defect in your model, and
`-on remote` gets an answer anyway.

Every run prints each e-mail its Send E-Mail nodes composed (nothing is sent) under its case — to,
cc, subject and the body's links — and `-json` carries them as `emails`. Read the links: a link to
the site root where the record was meant is the commonest notification defect.

### Writes stay in memory unless you ask for them

Rows a Write Records node writes are visible to the rest of that run — a Query Records node after it
reads them — and the branch's `data/default/data.sqlite` is left exactly as it was, so running the same
model twice is the same run twice. A model that wrote says so on stderr and names how many rows.

`-persist` merges the writes into the file instead, so a row a process wrote is there for the next
command and for the site preview; that run's log line names any record type whose writes will *not*
be kept, and why.

`-on remote` starts a real process on the server, which writes real data. `-on both` runs it both
ways and reports the divergence.

Start → Write Records → End is the shape most of a CRUD application is made of, and it is the shape
this covers. Build and run the model before wiring a form to it; see `write-records-patterns.md`
for choosing between a process-backed write and an inline one.

## Security

- `errorAlertGroupUuid` is required at creation — the group notified when an instance errors,
  not a permission grant. A checkout reports the same group under two other names,
  `errorAlertGroupName` and `notificationSettings.notifyGroups`, and neither is writable
- Six roles, not three: administrator, editor, manager, viewer, initiator, deny. `initiator`
  is who may start the process; set it in `security.yaml` (`security.md` "Process Models")

## Updating Process Models

**Always get before update** — `nodes` and `processVariables` replace entirely. Get the current
state, modify what you need, then send the full payload. In a branch this is automatic: the file
*is* the full payload, and a merge sends it.

Treat a 500 from a process-model write as **"state unknown", not "rejected"**: re-read the model and
reconcile before retrying.

**A node's `id` is its identity on the site.** A model the site already holds cannot change a node's
type under the same id — "node type cannot be changed on update" — so to replace a gateway with an
activity, give the new node an id no node of the model has used and point the connections at it.
`check` reports it (`node-type-change`).

## Common Pitfalls

- **Flat `startForm` or node `forms`** — reads as the `en_US` form, but a checkout writes the locale
  map, so it comes back as a diff you did not make
- **`data.outputs` on a Script Task** — must be `data.customOutputs`, with no `name`
- **`connections: [3]`** — must be `[{targetNodeId: 3, activityChained: true}]`, and
  `activityChained` is required
- **A `Version` input on Write Records** — that input belongs to Delete Records
- **XOR without conditions** — needs `decision.conditions` to branch
- **The index of a multiple node instance is `tp!instanceIndex`** — e.g. `index(pv!recipients, tp!instanceIndex)` in a Send E-Mail spawned once per recipient. `pp!index`, `pp!loopindex` and `pp!instanceindex` don't exist.
- **Missing `coordinates`** — required on every node, and it is the node's centre
- **Mismatched interface input names in `inputMap`** — keys must match the interface's input names
  exactly
- **A field path or `&` append in `saveInto`** — merges fine, but the local run reports `not run`
- **Interface must exist before referencing** — create the interface first (an unmerged draft is
  enough; its local id resolves at merge)
- **Forgetting cancel handling** — a form with Cancel needs an XOR after it to check the variable
- **Plain-text record type names sent to the server** — in a branch file the name form resolves at
  merge; anywhere else use the uuid-qualified format
