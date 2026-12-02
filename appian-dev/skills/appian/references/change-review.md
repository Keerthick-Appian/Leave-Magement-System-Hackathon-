# Reviewing a Change You Have Made

Review happens **after** the change, and most of it is a file read. The order that finds the most
for the least effort:

1. `appian-dev check` — does the file parse and fit the schema, and does every name in it resolve
2. **Run it** — `sail` renders a page from the files on disk; see `local-testing.md`. Nothing has
   reached the server yet, so this is where a wrong change is cheapest to find
3. Merge, and read what the merge reported
4. Read the file the merge re-checked out, and check the wiring the check cannot see
5. **Hand it back** — write a tour, so the developer reads your account at the objects it is about
   rather than as prose that names objects they then have to find

## What a Merge Already Proves

**All of this is about a merge to an environment** — `to=origin`, the default, or `to=env:<name>`. A
merge to another local branch (`to=branch:<name>`, or `appian-dev merge -to branch:<name>`) proves
none of it: it copies files, validates nothing, mints no uuid, and moves neither branch's merge base,
so both sides still report `localModified` afterwards. See *Where a merge goes* in
`branch-and-cli.md` before reading a branch merge's report as a merge.

A successful `merge_branch` checks out each object it wrote again and overwrites the local file with the server's copy. So after a merge, **the file on disk is the environment's state, not your draft**. That changes what verification means:

- If something you wrote is not in the file afterwards, the server did not take it. That is the check — not a second read through a tool.
- Server-assigned values appear at this point: `tableName`, `sourceFieldType`, `size`. Uuids and `versionId` are not written into files — a new object's ids are kept by the branch, and `appian-dev uuid` prints them; the version is the branch's to track, and the merge sends it.
- `branch_status` reports `same` for everything that merged — the merge re-checked those objects out, so it moved the merge base its default `against=base` reads. Anything still `localModified` did not merge.

So do not re-read an object to confirm a merge. Read the file, and read what the merge told you.

**What a merge reports, and what each outcome means:**

| Outcome | Meaning | What to do |
|---|---|---|
| `merged` | The object was written and the file re-checked out | Read the file for server-assigned values |
| `created` | A draft became a real object | Its `localId` is now a `uuid`, and its file no longer carries one; anything referencing it by `localId` is resolved |
| `conflict` | The environment moved since checkout | `diff` with `attribute=true`, then decide. Do not reach for `force=true` first |
| `validationError` | The server refused the content, **or** the file contains edits no endpoint accepts | Read the detail: it names the fields |
| `unchanged` | Only from a `branch:` destination: that branch already had exactly this version | Nothing. It is not a failure, and not work either |
| `deleted` | The object was removed, because its file was and you named it in `deletes` | Read the detail for where the copy went — to a branch it is a staged delete the target can revert |
| `error` | The request failed | Read the detail; see Error Interpretation below |

Two details worth reading carefully rather than skimming:

- **"these are read-only and were not merged: ..."** — the merge succeeded for everything else. The file now disagrees with the environment on exactly those fields. Revert them or accept them; they will keep being reported.
- **"(partially merged: ...)"** — a record type merge is not atomic. Each section item goes to its own endpoint, so an earlier item can be written before a later one fails. Re-sending the whole file is safe; assuming nothing happened is not.

## Before the Merge

`appian-dev check` is the verification that catches things early, and it answers in five layers, all of them decided locally:

| Layer | Answers | Authority |
|---|---|---|
| `parse` | Is the file valid YAML? | Local, definitive |
| `shape` | Are the fields and their types the ones this kind has? | Local, definitive |
| `structure` | Does a process model's flow hold together, and does each node output match the variable it is stored in? | A port of Appian's modeler validation — the half that never runs outside the browser |
| `referential` | Does everything this file points at exist? | The branch's files and its checked out graph |
| `resolution` | Does every rule, constant and function name an expression uses exist? | A static walk of the parse tree, plus the function palette the checkout cached |

Nothing is evaluated, which is what makes the answer worth trusting: a reference inside a branch no evaluation would take is checked too, and a broken rule is reported against itself rather than against everything that calls it. It also means the check says nothing about *types* — a rule called with a Text where it wanted a Date passes, and the server is what rejects it.

The function half of `resolution` is the one whose authority is not purely local, so read its findings for what they claim: with no cached palette an unrecognised name is `not checked` rather than passed, a name the palette's evaluator holds but its expression editor withholds is a **warning** (deprecated, or platform internal), and a name within two edits of a documented function is an **error** either way, because that is a typo however the palette answers. See `validation-checkpoint.md`.

An `error` finding blocks — treat it as work to do, not a warning. An `unknown` means the answer is not this branch's to give (an object in an application nobody checked out, or a reference the file already carried); it is neither a pass nor a failure. See `validation-checkpoint.md`.

`appian-dev lint` is the companion: Appian's own design guidance over the same expressions — an `ri!` that matches no declared input, an input nothing reads. For an expression rule or interface, and for any expression of a record type, site, portal, web API, process model or integration, `check` already reports as an error the guidance your edit adds, because the site refuses to save it; `lint` is the rest of it, as advice, and nothing runs it for you.

## What to Verify

Everything below is a file read or a grep — none of it needs a tool call. The `referential` layer of
`check` already answers "does this target exist"; what it cannot answer is whether the wiring is
complete and is the wiring you meant. A clean `check` over an action pointing at the wrong process
is still wrong.

| Object | In its file after the merge | Wiring to check by hand |
|---|---|---|
| Record type | `name`, `pluralName`, `description`; every field you added in `fields`, with the `fieldType` you meant. A new one comes back with `tableName`, `dataSourceName`, `schema` and per-field `sourceFieldType` filled in — read-only, the server telling you what it built | — |
| Relationship | the item in `relationships`, under the `relationshipName` you gave it | each direction the design traverses exists on the record type it is traversed from (below) |
| Interface, expression rule | `expression` is the SAIL you wrote, `=` and all | every `ri!` has a matching item in `inputs` — `lint` reports a miss, `check` does not |
| Process model | `nodes` holds what you added; every `targetNodeId` names a node that exists; `errorAlertGroupUuid` names a real group | `startForm`'s `interfaceUuid` resolves to a file in `interfaces/`; each `inputMap` key is an input on that interface and each value a process variable in this file; a User Input Task's `forms` interface resolves; a Write Records node's record type resolves; each script task `rule!` names a file in `expression-rules/` |
| Record type action / view | the `actions` and `views` items | an action's `processModelUuid` resolves to a file in `process-models/`; a view's `uiExpr` calls an existing interface through `rule!` (a view's own key is `urlStub` — views have no uuid in this API) |
| Site | `pages` present **in order** — order is meaningful and preserved — with `visibilityExpr` where needed | each `targetUuid` resolves to a file in the branch; each `cons!` in a `visibilityExpr` exists and is `type: GROUP` |
| Web API | `name`, `urlAlias`, `httpMethod`, `requestBodyType`, `expression` | — |
| Constant, folder | a constant's `type` and `value`; a folder's `parentFolderUuid` | — |
| Group | the file will *not* show a parent — `parentGroupUuid` is create-only and never returned | the hierarchy, in the branch's data store: `group_member_group` joined to `appian_group` (`security-patterns.md`), since a parent relationship is membership |
| Document | metadata only — the file says nothing about the bytes | — |

### Relationship Directions

A relationship is traversable only from the record type that declares it (`relationship-patterns.md`
"Bidirectional Relationship Rule"), and the reverse side lives in the *other* file. `appian-dev
check` will not tell you it is missing — a one-sided relationship is valid. Verify each direction the
design uses: after a MANY_TO_ONE on the FK side, if the design also queries from the target (a grid
of a customer's cases), open the target's file for the ONE_TO_MANY, and the same in reverse. For
many-to-many through a junction table, the junction needs a MANY_TO_ONE to each entity, and each
entity that lists its links needs a ONE_TO_MANY to the junction. Both files must be merged: a
relationship whose other half is still a local edit is not live.

### Renamed Inputs

What neither `check` nor `lint` catches is a **renamed** input. Renaming breaks every caller: grep
the branch for the old name before merging, and fix the callers in the same pass. (`check` catches
the arity half of it — a positional `rule!` call passing the wrong number of arguments — but not a
call that names the input that no longer exists.)

### Application Inventory

A draft is created in the branch's application on merge: its file's `appUuid` when it names one, and the branch's own when it names none. Membership is an application-level fact the branch files do not record, so nothing local can confirm it: `listApplicationObjects` reads it and `addObjectsToApplication` fixes a miss, both in the `appian-server` skill. This is worth checking only for an object created some other way.

### When to Skip Verification

- **Anything the merge re-checked out and `branch_status` calls `same`** — that is already the environment's state
- Deleting an object — if the delete succeeded, it is gone
- Searching and reading — nothing changed

## Discrepancy Handling

When the file disagrees with what you intended, diagnose before re-sending.

**A field you set is gone after the merge**
- It is read-only. The merge detail named it. `diff attribute=true` shows which side moved each field
- Correction: none available through the file. Say so, and name where it can be changed (usually Appian Designer)

**A field you set to null is still set**
- These endpoints cannot express "clear this" — sending null either stores the literal string or returns 500, so the merge refuses it and says `cannot clear these by setting them to null`
- Correction: set a real value, or make the change in Appian Designer

**A section item you added is duplicated**
- An item with no id is treated as new. Re-sending a file whose item still lacks its server-assigned id creates a second one
- Correction: re-read the file after a merge before editing it again — the id is there now

**A query, grid or reference traverses from a record type with no relationship that way**
- `'recordType!Customer.relationships.cases'` does not resolve: the relationship was added only on the other record type. A one-sided relationship is valid, just not traversable from the other end
- Correction: add the relationship to the file of the record type you traverse from — a ONE_TO_MANY on Customer to Case, on the same common fields as Case's MANY_TO_ONE — and merge it

**A `_local-` reference is reported as unresolvable**
- The draft it named was renamed or deleted. This is the `referential` layer's dangling-draft finding
- Correction: fix the reference to the draft's current `localId`, or by name, or to its `uuid` (`appian-dev uuid`) if it has since been merged

**An object is not in the application**
- Correction: `addObjectsToApplication` (`appian-server` skill)

### Discrepancy Reporting

1. State what you expected vs. what the file says
2. Explain the likely cause
3. Describe the corrective action
4. Re-validate and re-merge, then read the file again
5. If it fails again, report it with the merge's detail message verbatim — that message is the evidence

## Error Interpretation

Merge failures surface the server's status code and message. The categories still apply.

### Retry (Transient)

- **Timeout or connection errors** — retry once
- **500 with no specific message** — retry once. Note that some 500s are not transient: an empty site page list, or a null the API cannot express, come back as 500s and will fail identically
- **429** — pause, retry once

Retry at most once. Then treat it as persistent.

### Adapt (Wrong Content)

- **400 Bad Request** — the body is malformed or a value is invalid. Common causes: an invalid enum value, a custom field routed to the database-field endpoint (`isCustomField` missing), a duplicate name (`Group already exists with name: <name>`)
- **404 Not Found** — a uuid does not resolve. Print the right one with `appian-dev uuid <name or path>`. Never hand-edit a uuid
- **409 Conflict** — a uniqueness constraint, or a version conflict. For a version conflict `merge_branch` reports `conflict`: run `diff` before anything else
- **422** — syntactically valid, semantically wrong: an invalid relationship configuration, a circular dependency, a type mismatch

Most of these are catchable *before* the merge by `appian-dev check`. A 400 for something the local layers could have caught usually means the check was skipped.

### Escalate (Permissions or Prerequisites)

- **401** — credentials invalid or expired. Report it
- **403** — the operation needs higher privileges. Report the specific action denied
- **Read-only environment** — `checkout_branch`, `branch_status`, `diff` and `revert_object` work against a read-only environment, because comparing reads; `merge_branch` and `appian-dev test -on remote` do not. `appian-dev check`, `lint`, `fmt` and `itest` need no environment at all, so they are unaffected, and so is the local renderer — and so is `appian-dev diff` unless you point it at `origin` or `env:<name>`. **A merge to a branch is not governed by any environment's write policy**, since it writes no environment: `merge_branch to=branch:<name>` and `appian-dev merge -to branch:<name>` are allowed out of a branch whose origin is read-only, and what lands there is still a local change that branch has to merge onwards
- **Missing data source** — a new database-backed record type needs one. Creation copies the data source an existing record type uses; with no record type to learn from, the server picks arbitrarily and a read-only pick fails with "Access denied for user 'appian'"
- **Missing external system details** — an integration needs a connected system first. You can draft one (`appian-dev new connectedSystem`), but its base URL, credentials and any other value only the developer knows must come from them; creation names the prerequisite rather than inventing it

## Running It

Validation says an expression is well-formed against the type system. It does not say the
interface renders correctly, and a clean validate over a broken interface is the normal case, not
an unlucky one.

### Interfaces — render it locally first

If the interface is reached by a site page, drive it with `sail` against the local renderer: it
renders **the files on disk**, so an unmerged change is testable and iterating costs nothing. The
commands, how to address a page, and what to look at once it renders are in `local-testing.md`.
Fix the file, re-check, render again. Then merge.

A `-1` in rendered text is a `.totalCount` read from a query that did not set `fetchTotalCount: true`
(the default is `false`). Set it, or count with `a!aggregationFields()` and a COUNT measure.

`appian-dev itest` turns the walk that found the bug into a transcript the next change has to keep
passing. Record it while the session is still in your terminal — same file, same commands.

For an interface not on any page, `appian-dev test <path> -on remote` runs its stored cases against
what is **merged**, not what is in your file, so it costs a merge per attempt. Rendering the server's
own copy through the proxy is the `appian-server` skill.

### Process Model Checks

- The connection graph forms a valid path from Start to End — every node reachable
- XOR gateways have `decision.conditions` whose `targetNodeId`s name existing nodes
- No orphan nodes (no incoming or outgoing connections), except Start and End
- `appian-dev test <path>` runs it **locally**, with no server: naming a model evaluates it. Add
  `-on remote -adhoc` to run it on the server instead — that starts a **real process** there,
  and a process that runs writes data — know what the model does first. The verdict is the process's
  own final state: `COMPLETED` passes, `PAUSED_BY_EXCEPTION` fails, and a model with an attended node
  comes back still running, which is *not run* rather than a pass

For references between objects (record actions, start forms, summary views, site pages), see "What to Verify" above.

## Handing the Change Back: Write a Tour

A finished change still has to be explained, and prose in a chat window is the wrong shape for it: it names objects the reader then has to go and find, in an application of a thousand of them, and the finding is where the explanation is lost.

Write a **tour** instead — `.devmcp/tours/<name>.yaml` in the branch directory. The developer opens it on the branch's map and is walked through the objects you want to talk about: the camera goes to each one, your sentence sits beside it, and a double-click opens the object's own definition. The account and the evidence for it are on the same screen.

The grammar, and what separates a tour worth reading from a restatement of the diff, are in
**`tours.md`**. Write it before the merge the developer is being asked to approve, not after — a tour
is how they decide.
