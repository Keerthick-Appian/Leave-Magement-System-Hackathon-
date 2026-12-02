# Runtime Data: Reading a Site's Rows, and Making a Site Match a Branch

## Table of Contents

- [Design data and runtime data](#design-data-and-runtime-data)
- [Reading rows](#reading-rows)
- [`push_data`: the mirror](#push_data-the-mirror)
  - [What it mirrors, and what it will not](#what-it-mirrors-and-what-it-will-not)
  - [The dry run is the plan](#the-dry-run-is-the-plan)
  - [`expectDeletes` and `expectRemoves`](#expectdeletes-and-expectremoves)
  - [What a push costs](#what-a-push-costs)
- [Pushing to a different site than you checked out from](#pushing-to-a-different-site-than-you-checked-out-from)
- [Group membership](#group-membership)

---

## Design data and runtime data

A record type's *definition* — its fields, relationships, views, actions, filters — is design data and
lives in `record-types/<name>.yaml`. Its **rows** are runtime data and live in the branch's
`data/<scenario>/data.sqlite` store, filled by `checkout_branch runtimeData=true` or by the checkout screen's row
fetch. A group's *definition* is `groups/<name>.yaml`; its **members** are runtime data in the same
store.

That distinction decides everything here. Editing a field is a file edit and a `merge_branch`
(`appian` skill). Changing a row is `push_data`, and a row is not a version of anything: there is no
merge base, no conflict state and no revert.

The local store is a **copy taken when the rows were checked out**. A change made on the site
afterwards does not appear in it, which is why a locally rendered page can be correct and still
disagree with the live site. `branch_status data=true` says how the two compare, per record type and
per group; it implies a read from the environment and is the expensive part of a status.

---

## Reading rows

`listRecordData(uuid, limit, offset)` returns CSV — a header row of field names, then rows. It takes a
record type uuid and nothing else, which is exactly why it survives in local mode: reading a table on
a site with **no branch registered** has no other spelling. For a site that does have a branch,
prefer the branch's own store, or `branch_status data=true` to see how they differ.

Column headers are field names as the record type defines them. Custom (computed) fields are not
there: they have no column, they are evaluated on read, and nothing can write them.

**Every read is the signed-in account's view.** Rows are read through the record type's row security
(its security expression or security rules) as the account the environment signs in as, and nothing
reads past it. So `checkout_branch runtimeData=true` fills a secured record type's table with only the
rows that account may see — often none. The result names each one: `runtimeData.rows.filled[].rowSecurity`
says what filtered it and `runtimeData.rows.readAs` whose view it is, and the summary says it in words.
Such a table is not empty and the checkout did not fail. To work with more rows, write them in
`data/default/rows/<record type uuid>.csv`, or check out signed in as an account the security lets see
every row; never loosen the security to fill the table, since that change ships with the application.

---

## `push_data`: the mirror

`push_data` makes an environment's runtime data match the branch's data file. It is the counterpart of
`checkout_branch(runtimeData: true)` pointed the other way, and it is what gives two sites a common
image.

> **It is a mirror in which the local file wins.** Only-local → inserted. Both, differing → updated.
> **Only on the server → deleted.** A row somebody else added to the site is destroyed, not reported
> as a conflict, because there is no merge base that could tell the two apart. Group memberships are the
> exception: the branch keeps what it read of each group, so a member only on the server is removed
> only when the branch read it and took it out.

That is more destructive than a merge, and deliberately so — the alternative was seven tools that
wrote rows and members nothing local knew about, leaving the next render disagreeing with the site
for a reason no diff could name.

Nothing local is written by a push. It needs a **writable environment**.

### What it mirrors, and what it will not

| | Mirrored | Why |
|---|---|---|
| Record rows | **yes**, per record type | Keyed on the record type's identifier field. The rows are the ones local runs read: `data/<scenario>/rows/<uuid>.csv` where the record type has one (the report's `source` names it), the data file's table otherwise |
| Group memberships — users and member groups | **yes**, per group | Direct edges only, which is also all the checkout fetches. Not a full mirror: a member only on the server is removed only if the branch read it from the site (`syncUsers` or `runtimeData`) and has since taken it out; any other is left in place and counted as `notRemoved` |
| Group *administrators* | no | No route reports who administers a group, so there is nothing to diff against |
| Users | no | `/users` is read-only. Minting site users is not a branch's business |
| Group *definitions*, group types | no | Design objects — `groups/*.yaml`, and `merge_branch` |
| Custom (computed) fields | no | No local column, and the server would reject them |

A record type whose identifier field has no local column cannot be pushed — there is no key to mirror
on — and is refused **by name**, not skipped silently.

At least one of `rows` and `memberships` must be set. Neither defaults to true, because both destroy
the server's data.

`recordTypes` and `groups` narrow the push by uuid. Anything not named is left exactly as it is on the
server; the mirror's scope is what you asked for, not the whole store.

`scenario` names which of the branch's worlds — a directory under `data/` — is the authority, and is
`default` when left out. Name the world, not a file, because pushing the wrong world's rows cannot be
undone.

### The dry run is the plan

```
push_data branch=… rows=true dryRun=true
```

A dry run computes the whole plan and writes nothing. Its report is per record type and per group,
and its counts are exactly what a real push would do. It needs no `expectDeletes`, and it is the only
way to learn the counts you need.

`diff <uuid> data=true` is the same plan for one object; `branch_status data=true` is the index of
every object whose data differs. All three are read-only.

**Start with the dry run every time.** Not as a ceremony — as the way you find out whether the thing
you are about to do is the thing you meant.

### `expectDeletes` and `expectRemoves`

A push that would delete anything is **refused** until you state each target's exact count:

- `expectDeletes` — record type uuid → number of rows you accept destroying
- `expectRemoves` — group uuid → number of members you accept removing

Two maps, not one, so a table's deletions cannot be satisfied by a group's removals. Checked per
target: a stale count refuses the **whole** push and nothing is written. A push that deletes nothing
needs neither.

This is the same property `merge_branch`'s `deletes` has — the caller accepts a specific quantity,
not "something" — without having to list thirty thousand primary keys. It means a count that moved
between your dry run and your push stops you, which is the case it exists for.

Show the developer the dry run's numbers before the push. "This deletes 412 rows from CM Case" is a
sentence they can answer; "pushing data" is not.

### What a push costs

A mirror reads the whole table on **both sides** before it writes anything. On a large reference table
that is many requests before a single write, and the write cost if the sides differ is much higher
again. `maxRows` skips a record type larger than the cap and reports the count, which is the lever on
what a push costs.

One record type is one unit: a failure leaves that table as it was and is reported, rather than
leaving it half filled. Inserts run parents before children and deletes the other way, because the
server's tables may declare foreign keys the local ones do not.

---

## Pushing to a different site than you checked out from

Sound **only where the identifier means the same thing on both sides** — a reference table, or a
natural key like a state code or an ISO currency.

Two sites advance an auto-increment id independently. Row 41 on one site and row 41 on the other are
unrelated rows that happen to share a number, and the mirror will overwrite one with the other while
reporting a clean update.

**The signature is a dry run reporting `unchanged: 0` over two non-empty sides.** Every row differs,
nothing matches, and the key is the reason. When you see it, do not push that record type — say what
the reading means rather than repeating the push with a wider expectation.

---

## Group membership

Membership is mirrored member by member, adds and removals both, over the groups the branch carries
— the same scope the checkout fetches. Only direct edges: a user who is in a child group is not a
direct member of the parent, and the mirror does not treat them as one.

Local group ids are **minted** by the checkout, not the server's, so a member group is resolved
local id → name → `groups/*.yaml` → uuid. That is the checkout's two-step run backwards, and it means
a member group whose definition the branch does not carry cannot be resolved.

Removal is one request per member, so a group losing forty people costs forty requests. The report
counts them, because that is the cost.

Note the asymmetry worth stating when you report a membership push: a group's YAML file shows
`members: null` and always will. Membership is not in the file at all — it is in the data store — so
nothing about the file tells you whether the push did what you wanted. The dry run, and a re-read
afterwards, are what tell you.
