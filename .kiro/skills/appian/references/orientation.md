# Orienting in an Application

A real Appian application is three hundred to thirteen hundred objects. Reading it file by file is
not orientation, it is an inventory, and it costs more than the change you were asked to make.

The branch carries two generated files that answer the questions orientation actually asks. Read
`.devmcp/overview.yaml` first, whole. Then grep `.devmcp/objects.txt` for the objects the task
names. Open YAML files only once you know which ones matter.

Both are regenerated on every change, so they are never stale relative to your own edits.

---

## `.devmcp/overview.yaml` — the application at a glance

About seventy lines, and worth reading start to finish before anything else. It answers: how big is
this, what is it made of, where is it entered, and what does the work revolve around.

```yaml
application: CM Case Management
uuid: _a-0000abcd-...
objects: 327
editable: 241
counts:
  RECORD_TYPE: 67
  RECORD_VIEW: 66
  CONSTANT: 60
  EXPRESSION_RULE: 53
  INTERFACE: 40
  PROCESS_MODEL: 10
  ...
layers: {inbound: 6, process: 163, context: 158}
entry_points:
  - type: SITE
    name: CM Case Management
    file: sites/CM_Case_Management.yaml
    uses: [Admin, Case Manager Dashboard, Intake, My Cases, Reports]
  - type: SITE_PAGE
    name: Case Manager Dashboard
    uses: [CM_CaseManagerDashboard]
  ...
main_records:
  - name: CM Case
    file: record-types/CM_Case.yaml
    actions: [Accept, Assign Owner, Edit Case, Unassign]
    views: [Summary (CM Case)]
    filters: [caseState, ownerAssignment, priority, status]
  ...
other_records: [CM Case Type, CM Customer, ...]
```

What each part is for:

| Key | What it tells you |
|---|---|
| `objects` vs `editable` | `editable` counts objects with a file on disk. The difference is the sub-objects — record views, actions and filters, site pages — which live inside their owner's file, not in one of their own. A count that looks short is usually this. |
| `counts` | Where the mass is. Sixty constants and ten process models is a different application from ten constants and sixty process models, and it changes where you look first. |
| `layers` | How the graph divides: `inbound` is what users reach (sites, pages, portals), `process` is the rules and interfaces doing the work, `context` is the record types and data. |
| `entry_points` | **Start here for "where does the user see this".** Every site and page, with the interfaces each one uses. A feature the developer named by what they clicked is found here in one read. |
| `main_records` | The record types with actions, views or filters on them — the ones the application is *about*, with their files named. |
| `other_records` | The rest, mostly lookup tables. Names only, because that is all you need to know they exist. |

The file is generated, carries a "do not edit" header, and is rewritten on every change. Do not
edit it and do not commit reasoning to it — write a plan (`change-planning.md`) or a tour
(`tours.md`) instead.

---

## `.devmcp/objects.txt` — one grep, one complete answer

One line per object, including the ones `overview.yaml` does not list:

```
<name> | <TYPE> | file: <path> | uses: <names> | used-by: <names>
```

```
Accept | RECORD_ACTION | uses: CM Accept Case, CM Case | used-by: CM_caseForm
Admin | SITE_PAGE | uses: CM_CaseTypeGrid | used-by: CM Case Management
Intake Checklist | DOCUMENT | file: documents/Intake_Checklist.yaml | uses: CM Case Documentation
```

`file:` is absent for the sub-object kinds that have no file of their own — a `RECORD_ACTION`, a
`RECORD_VIEW`, a `RECORD_FILTER`, a `SITE_PAGE`. To edit one of those, find its owner in `used-by:`
and open that file.

**This file is for slicing, not reading.** It is hundreds of lines long. Grep it, anchored:

```bash
# What is this object, and what is on either side of it?
grep "^CM_QR_getCaseDetails | " .devmcp/objects.txt

# Everything that references it — the blast radius of a change to it
grep "used-by:.*CM_QR_getCaseDetails" .devmcp/objects.txt

# Every object of a kind
grep " | PROCESS_MODEL | " .devmcp/objects.txt

# Everything whose name carries a feature's prefix
grep "^CM_SC_" .devmcp/objects.txt
```

Anchor the name with `^` and the trailing ` | `. Without both, a name that is a prefix of another
name matches the wrong object, and a name appearing in someone else's `uses:` list matches when you
wanted the object's own line.

**`used-by:` is the cheap blast radius, and it is not authoritative.** It is derived from what the
checkout could see: it covers this application and misses objects in applications nobody checked out,
and it does not distinguish a runtime call from a structural reference. Before deleting anything, use
`getObjectDependents` (`appian-server` skill), which is authoritative.

---

## A working order

For a change the developer described in their own words:

1. **Read `overview.yaml`.** You now know the application's size, shape and entry points.
2. **Find the surface they meant.** If they named a screen, it is in `entry_points` — the page names
   the interface. If they named a thing (a case, an application, a policy), it is in `main_records`.
3. **Grep `objects.txt` for that object.** Its `uses:` is what it depends on; its `used-by:` is what
   breaks if you change its shape.
4. **Open the files.** The one you are changing, and the ones its `uses:` names that you will have to
   understand to change it correctly.
5. **Load the reference for the kind** from `reference-map.md`, then edit.

For a change described by object name, skip to step 3.

What not to do: list every directory, read every record type, or grep the whole branch for a
substring. `objects.txt` is the index those attempts are reconstructing, and it already holds the
answer.

---

## When the graph is what you want

`.devmcp/graph.json` is the machine-readable form of the same thing — nodes with uuid, type and
name, plus the edges between them. It is large and is not meant for reading; the two files above are
projections of it. Reach for it only when you need something the projections do not carry, such as
an edge's own attributes, and then read it with `jq` rather than with Read.

appian-dev's web interface draws that graph as a map, which is where a **tour** puts the
developer: your sentence beside each object, the camera on it. That is the shape orientation takes
when it is *your* account being read rather than yours being written — see `tours.md`.

---

## What orientation cannot tell you

- **Whether an object is correct.** `objects.txt` says an interface exists and what it uses. Whether
  it renders is `sail` (`local-testing.md`).
- **What rows exist.** Record data is not design data. A branch's `data/` store holds a copy taken
  when rows were checked out; the site's current rows are `listRecordData` (`appian-server` skill).
- **What is *not* in the application.** A kind that does not check out — an AI agent, a robotic task
  — appears in the graph as a node with no file, so the application reads as complete and the object
  is unreachable from here. A checkout reports those as skipped. Decisions and AI skills used to be
  in that list and are not: both have files now.
- **Who else uses an object.** `used-by:` is this application only. Cross-application references are
  `getObjectDependents`.
