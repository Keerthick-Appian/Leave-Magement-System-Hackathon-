# Sites

## The Object File

`sites/CM_Case_Management.yaml`:

```yaml
description: Case management application site
displayName: Case Management
name: CM Case Management
pages:
  - iconId: f015
    name: Dashboard
    targetUuid: <dashboard-interface-uuid>
    type: INTERFACE
    webAddressIdentifier: dashboard
  - iconId: f03a
    name: Cases
    targetUuid: <cases-interface-uuid>
    type: INTERFACE
    webAddressIdentifier: cases
  - iconId: f013
    name: Admin
    targetUuid: <admin-interface-uuid>
    type: INTERFACE
    visibilityExpr: a!isUserMemberOfGroup(loggedInUser(), cons!CM_ADMIN_GROUP)
    webAddressIdentifier: admin
webAddressIdentifier: case-management
```

`new_object` kind `site` needs an interface to point at, and creates the file with one page already wired to it. Add the rest by appending to `pages`. A site cannot have zero pages: the server refuses an empty page list ("Site must contain at least one SitePage"), and it comes back as a 500 rather than a validation message, because nothing local checks it.

**The interface that page points at is the branch's choice, not yours** — one is picked from what the branch holds, preferring one that declares no rule inputs, because a page passes no parameters and so every input an interface declares is null when the page renders. The create's report names the interface and lists the inputs it declares; if it lists any, that page shows an interface missing its arguments — an interface written to show one record shows nothing there. Edit `pages[0].targetUuid` to point somewhere else, or draft an input-less interface first.

## Page Types

A page's `type` is one of nine values, and the type decides what kind of object `targetUuid` names. Seven types take a target; two refuse one.

| `type` | What the page shows | `targetUuid` | Renders locally |
|---|---|---|---|
| `INTERFACE` (the default) | an interface object | interface UUID | yes |
| `ACTION` | a process model's start form | process model UUID | yes |
| `RECORD_LIST` | a record type's configured record list | record type UUID | no |
| `TEMPO_REPORT` | a report | report UUID | no |
| `TASK_REPORT` | a report — the same stored kind as `TEMPO_REPORT`, one flag apart | report UUID | no |
| `PHQ_DASHBOARD` | a Process HQ dashboard | dashboard UUID | no |
| `DATA_FABRIC_INSIGHTS` | the Data Fabric Insights home page | **none** — the page is described entirely by `dfiConfig` | no |
| `PAGE_GROUP` | its `children`, rather than a target; requires an `iconId` | **none** | each child answers for itself |
| `UNKNOWN` | **read-only.** How a page whose target kind this plugin build cannot name is reported, so the gap is visible instead of being mislabelled as an interface. `targetTypeQname` carries the raw stored QName. Refused on write. | — | no |

Passing `targetUuid` for one of the two types that take none is refused, and so is a type this Appian version does not support (the refusal names the type).

`targetUuid` is the target object's uuid, printed by `appian-dev uuid` — `interfaces/<name>.yaml` for an interface, `record-types/<name>.yaml` for a record list, `process-models/<name>.yaml` for an action; the files hold none. If the target is still an unmerged draft, use its `localId` — it resolves at merge time, provided the draft is merged first.

**Only `INTERFACE` and `ACTION` pages render locally** (`appian-dev serve`, and the page cases `appian-dev test` grades). Every other type is assembled by the platform out of something the page does not carry, so the local runtime answers with the type it found rather than a guess — see `local-testing.md`.

## Naming Conventions

Three name-related fields:
- `name` — internal object name in Appian Designer: `PREFIX DisplayName` (e.g., `CM Case Management`, `CM Employee Management`)
- `displayName` — user-facing, navigation menu: `Case Management`
- `webAddressIdentifier` — URL slug: `case-management` (produces `/sites/case-management`)

### Web Address Rules
- Lowercase kebab-case
- Short and descriptive
- Unique across environment
- Does not auto-update if display name changes

## Required Parameters

- `name`, `displayName`, `webAddressIdentifier`, `pages` (at least one)

## Page Configuration

Each page needs:
- `name` — tab title in navigation bar
- `targetUuid` — the object the page shows; which kind depends on `type` (see **Page Types** above). Omitted for `DATA_FABRIC_INSIGHTS` and `PAGE_GROUP`.

Optional:
- `description`
- `iconId` — icon hex code (e.g., `f015` for home, `f03a` for list, `f080` for analytics, `f013` for settings, `f0c0` for users). Required for a `PAGE_GROUP`.
- `visibilityExpr` — SAIL expression returning true/false for current user
- `titleExpr` — an expression producing the title, for a page titled dynamically. A page's title is one stored column holding *either* a static name *or* an expression, so exactly one of `name` and `titleExpr` is set: when a read returns `titleExpr`, `name` comes back empty, and passing that empty `name` back would convert the expression title into a static blank one.
- `children` — a `PAGE_GROUP`'s child pages, each the same shape as a page
- `dfiConfig` — the configuration of a `DATA_FABRIC_INSIGHTS` page: `contextType: FULL` puts every
  record type the viewer can see in scope, `contextType: FILTERED` limits it to
  `contextRecordTypeUuids: [...]`. `contextType` is required, so `dfiConfig: {}` is refused — in a page
  group's child page as well as at the top level

## Typical Structure

1. **Dashboard** — KPIs, charts, key indicators (first = default landing)
2. **Record list pages** — lists of records users work with
3. **Action pages** — initiate processes
4. **Admin page** — restricted via visibility expression (last)

## Page Ordering

Pages appear in the `pages` array order. First page = default landing page.

## Visibility Expressions

A page's `visibilityExpr` returns a Boolean for the current user; omit it to show the page to everyone who can access the site. Use a Group constant, as in the Admin page above (`a!isUserMemberOfGroup` already returns a Boolean — no `if(..., true, false)` wrapper). For several roles, `or()` the checks — see `security.md` "Role-Based Access Patterns".

Groups and group constants must exist before site creation (the expressions reference them).

## Updating Sites

**`pages` is full replacement** — the file's list is the site's whole list, so a page removed from it is removed from the site at merge. Edit the checked out file in place rather than writing a fresh `pages` list.

## Dependency Position

Sites come late — after the objects their pages point at. Every object a `targetUuid` names must exist first, on the site or as a draft in the branch; the merge sends a draft target before the site (SKILL.md "Merge Order").

## Common Pitfalls

- **Not associating with application** — `appian-dev new` puts an object in the application, which is where its default security comes from; an object made elsewhere has neither
