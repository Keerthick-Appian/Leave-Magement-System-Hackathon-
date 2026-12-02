# Running a Change: `sail` and `itest`

## Table of Contents

- [Why running beats reasoning](#why-running-beats-reasoning)
- [Two things you can drive](#two-things-you-can-drive)
- [Finding the local server](#finding-the-local-server)
- [The sail loop](#the-sail-loop)
- [One interface by itself: `sail preview`](#one-interface-by-itself-sail-preview)
- [Rendering as somebody else](#rendering-as-somebody-else)
- [Exploring without keeping it: `checkpoint` and `restore`](#exploring-without-keeping-it-checkpoint-and-restore)
- [When a page refuses instead of rendering](#when-a-page-refuses-instead-of-rendering)
- [Seeding rows without a server](#seeding-rows-without-a-server)
- [The world a run is answered in: `data/<scenario>/`](#the-world-a-run-is-answered-in-datascenario)
- [Pinning the walk: `appian-dev itest`](#pinning-the-walk-appian-dev-itest)
- [What `sail` cannot reach](#what-sail-cannot-reach)
- [What a `test` pass is worth](#what-a-test-pass-is-worth)

---

## Why running beats reasoning

An appian-dev branch is an isolated copy of the application. Editing a file changes nothing on the
Appian server, so the cheap way to find out whether a change works is to **run it**, not to reason
about it beforehand. `sail` renders a page from the command line and drives it — clicks buttons,
fills fields, reads back what a user would see.

That is what makes phase 4 of `change-workflow.md` work: make the change you think is right, then look. And
`appian-dev check` cannot substitute, because a clean check over a broken interface is the normal
case: resolving every name in an expression says nothing about whether the grid fills or the button
saves.

---

## Two things you can drive

| | What it renders | Reaches the Appian server |
|---|---|---|
| **Local renderer** | the files on disk, including your unmerged edits | no |
| **Environment proxy** | the environment's own copy | yes — buttons fire the real smart services |

**The local renderer is the one that tests an unmerged change.** The proxy renders what is already
live, so it answers "what does the current application do", not "does my edit work". Everything below
is the local renderer unless it says otherwise.

The proxy needs a writable environment and a render session a person opens: the password is held in
memory only and asked once per server run, and no tool here takes one as an argument, because a
password passed to a tool would be in this conversation's transcript. The developer supplies it in
appian-dev's web interface, or with `appian-dev login -password "<environment>"` at a terminal.
Addressing the proxy is `list_renderable_pages`, in the `appian-server` skill; if it says no session
is open, say so and ask.

### Finding the local server

The port is assigned at startup and written to `~/.appian/appian-dev-endpoint.json`:

```bash
BASE=$(jq -r .baseUrl ~/.appian/appian-dev-endpoint.json)   # http://127.0.0.1:54099/
```

The value carries a trailing slash. The two prefixes are:

```
${BASE%/}/api/branches/Issue%20Tracker/live      # the local renderer, for a branch named "Issue Tracker"
${BASE%/}/api/environments/MattCP%208/live        # the proxy, for an environment named "MattCP 8"
```

A space in a branch or environment name is normal and arrives percent-escaped. Keep it escaped — do not
decode it and do not escape it twice (`%2520` is a different, wrong address).

The local renderer's prefix takes two optional segments, in this order, before anything else:

```
${BASE%/}/api/branches/Issue%20Tracker/live/in/<world>/as/<user>
```

`/as/<user>` is **who the page renders as** — see *Rendering as somebody else* below — and
`/in/<world>` is **which world under `data/` it is evaluated in**: that world's rows *and* its
hand-written answers to the calls this runtime cannot make, all of it selected at once. See *The
world a run is answered in* below; `-scenario` is the same selection on the command line. Both
segments are omittable, `default` is the world taken without one, and the bare prefix means what it
always meant. They are path
segments rather than query parameters because the runtime writes every URL the page then asks for
out of this prefix: a query would survive one request and the page would revert on the first click.

---

## The sail loop

`sail` is **its own binary**, not an `appian-dev` subcommand — `appian-dev sail …` runs nothing and
answers with where the binary is and the command you meant. Its own `--help` quick start describes
the environment story; the local story is the two lines below, and it needs no credentials for them.

```bash
S=$(jq -r .baseUrl ~/.appian/appian-dev-endpoint.json); S=${S%/}

# Once per base. No credentials: the base holds its own session, so login only checks readiness.
sail login "$S/api/branches/Issue%20Tracker/live"

sail pages irm-issue-tracker                      # what the site offers, in tab order
sail load irm-issue-tracker issue-dashboard       # fetch it and list what is on it
sail interact irm-issue-tracker "Priority" 2      # a dropdown takes the 1-BASED index
sail interact irm-issue-tracker "Submit"          # a button or link takes no value
sail show irm-issue-tracker                       # re-read, without contacting anything
```

The site is named by its `webAddressIdentifier` — the key at the top level of its file in `sites/`,
not its `name` or `displayName`. A page is named by its own `webAddressIdentifier` or by the label on
its tab.

Then edit a file, and `sail load … --fresh` to see the change. Nothing has touched the server.

### What the output is for

Every command that leaves a UI on screen ends by listing what you can address next, quoted exactly as
it must be passed. Unquoted lines are there to be **read**, not driven: `<display>` is text on the
page (including a chart's plotted values, so the numbers need no second look) and `<url>` is a
hyperlink no `sail` command can follow.

- `show` sends no request. Re-reading a page is free; do it rather than reloading.
- `load` over a page you have interacted with is **refused**, so entered values are not silently
  discarded. `--fresh` says you meant to start over.
- `--json` for machine-readable output; `--data-dir` to hold two pages at once, or to isolate
  concurrent runs.
- `sail interact --help` has the value formats for the other field types.

### What to look at

Rendering it is not the check; reading it is.

1. No error on the page — an interface that fails to evaluate says so where a component should be
2. No `"-1"` in rendered text — a failed `.totalCount` or a broken query
3. Grid cells hold strings or proper component objects, **not** serialized `"[@attributes=…"` text
   (that is a link or a complex object sitting in a value slot)
4. A filtered grid shows fewer rows than the unfiltered count — that is what proves the filter runs
5. Alert and count cards show non-negative integers
6. The values are the values you expected, not merely present

### One interface by itself: `sail preview`

An interface that takes inputs, a process's start form, a record action's form: none of them has a site
page of its own, and **you do not need to make one**. Log in to the branch's live prefix as usual, then:

```bash
appian-dev uuid interfaces/IRM_Issue_Form.yaml     # interfaces/IRM_Issue_Form.yaml: <uuid>, or a draft's local-… id
sail login "$S/api/branches/Issue%20Tracker/live/as/j.smith"
sail preview <that uuid or local id> --case 2
sail interact preview "Title" "Server down" "Submit"
```

- `--case N` is the **1-based position** of a stored test case in the interface's file; its inputs fill
  the interface's. Without it the default case does, and an interface with none renders its inputs as
  typed nulls. To preview with other inputs, add a test case to the file.
- The preview is then the page named **`preview`**: `interact`, `show` and `reload` drive it as they
  drive a site page. It is not a form of a process — a submit renders the interface again rather than
  going on to a task — and `back` has nothing to return to. Saves and record writes go to the branch's
  world, as on its site pages.
- A temporary site page used to be how to look at one of these, and it had to be removed before the
  merge. Do not make one.

**What the local runtime warns about prints under the headline**, as `local runtime: …` lines
(`runtimeWarnings` in `--json`). Read them: the one that matters most is a click the runtime **dropped**
because the component is held in a local, as the site drops it — without the line, the typing simply
vanishes.

### Rendering as somebody else

**`sail` can drive a page as any account the branch holds.** The account is a segment of the address
it logged in against, not a flag and not a credential:

```bash
sail --data-dir /tmp/reviewer login "$S/api/branches/Issue%20Tracker/live/as/j.smith"
sail --data-dir /tmp/reviewer load irm-issue-tracker issue-dashboard
```

That is what `loggedInUser()` answers, and therefore what every
`a!isUserMemberOfGroup(loggedInUser(), …)` on the page is asked about. Nothing is authenticated —
there is no session and no password on this path — so this is **identity selection, not a login**.
It is also not a bypass: security then evaluates for real as that account.

- **The name must be an account the branch's mirrored directory holds**, which is whoever
  `checkout_branch runtimeData=true` fetched. List them with
  `sqlite3 data/default/data.sqlite "select username from user_profile;"`, or
  `GET /api/branches/<Branch>/render-users`, which also answers the account the bare prefix uses and
  the `asPrefix` to append an escaped name to. A name the directory does not hold is refused with the
  list of ones it does.
- **Percent-escape the username** the same way as the branch name, if it holds anything that needs it.
- **It is per login, not per command.** The identity is part of the prefix the runtime bakes in, so
  switching account means logging in again. Give each account its own `--data-dir` and both sessions
  stay open side by side, which is what makes the comparison below one command each.
- **One session directory per agent.** Without `--data-dir` or `SAIL_HOME`, every `sail` on the machine
  shares `~/.sail`: two agents driving pages at once log each other out and drive each other's pages, and
  nothing says so. A subagent sets `export SAIL_HOME=/tmp/sail-<name>` before its first login.
- **This is the way to test as a persona — never by editing the site.** Do not change a role rule, a
  group's members or a "who is the current user" rule on a shared site to make it answer as somebody
  else: every person using that site gets the impersonation while it lasts, and a probe left unrestored
  ships. A bench agent did exactly that for three minutes. What only the site can show as a persona
  (`test -on site -user` is refused) is said as unverified, not probed into.

**Grade both sides.** A gate that renders the same page for an admitted account and an excluded one is
not a gate, and that is the mistake this exists to catch:

```bash
sail --data-dir /tmp/reviewer login "$S/api/branches/Issue%20Tracker/live/as/j.smith"
sail --data-dir /tmp/outsider login "$S/api/branches/Issue%20Tracker/live/as/a.other"
sail --data-dir /tmp/reviewer load irm-issue-tracker issue-dashboard
sail --data-dir /tmp/outsider load irm-issue-tracker issue-dashboard
```

**And grade the empty side.** A view scoped to the person looking — *my* team, *my* reviews, the
reports *under* me — has a third account worth driving: one for whom the scope holds **nothing**. A
query answering no rows is the path the sample personas never take, and the one most likely to pass
a null into something that refuses it: bench run 022's dashboard rendered for both managers its agent
drove and raised "A null parameter has been passed" for the one with no indirect reports, on the site
and here alike. Pick, or seed, a user for whom each scope is empty, and drive that scope as them.

`appian-dev test -user` answers the same question for a record type's or a site's **gates**, over
every page or every view at once and with no base URL to find. Use it for the sweep; use the
addresses above when you need the page itself — its components, its grid, a button pressed.

---

## Exploring without keeping it: `checkpoint` and `restore`

**A `sail` session's writes are real.** Driving a page through `/live` is not a dry run: a button
that calls Write Records changes `data/<world>/data.sqlite`, a submit that starts a process leaves a
run in `data/process-runs/`, and a node that waits leaves a pause. That is deliberate — it is what
makes the next click, a second `sail` client, `appian-dev eval` and the browser all see one world —
but it means walking a create flow four times leaves four rows behind, and the grid you read
afterwards is not the grid you started with.

Copy the data aside first, and put it back when you are done:

```bash
appian-dev checkpoint before-sla-spike   # the rows, the paused runs, the uploads, the run journals
# ... sail login, load, interact, submit; appian-dev itest -persist; whatever you like
appian-dev restore before-sla-spike      # back to where you started
appian-dev checkpoint -list              # what this branch holds
appian-dev checkpoint -delete before-sla-spike
```

Five things worth knowing before you rely on it:

- **It is the branch's data, not one world.** There is no `-scenario`: the run journals belong to no
  world, and a checkpoint of one world would put half a branch back and say nothing about the half it
  did not hold.
- **It copies state, never anything you wrote.** Every world's `*.sqlite` and its
  `documents/` — the bytes a file upload left, which a record row names and nothing else does — plus
  `data/process-runs/`. `scenario.yaml`, `function-mocks.yaml`, `integration-mocks/` and the object
  files are untouched by both verbs, so a restore cannot discard a mock or an edit you made while
  exploring. `appian-dev revert <path>` is the undo for object files; this is the undo for data.
- **A restore deletes a run journal or an uploaded file it does not hold**, and names each in its
  report: both are named by state it has just replaced, so leaving them would leave a journal for a
  run whose rows are gone and bytes no row reaches. A whole *world* created since the checkpoint is
  the exception — its rows are left alone and reported, because nobody asked to lose them.
- **`restore` saves what it replaces.** It writes the current data to a checkpoint called
  `before-restore` before touching anything, so `appian-dev restore before-restore` undoes a restore
  of the wrong name.
- **A busy database is refused, not copied.** A `-journal`, `-wal` or `-shm` file beside a database
  means something is writing to it or something died mid-transaction, and a copy taken then would
  hold neither state. Both verbs stop and say which file. A server serving the branch is otherwise
  fine: a restore renames over each file, so a request already in flight finishes against the world
  it started in, and the next request picks the restored data up.

This is the undo for an **interactive** session, where the point is that the writes are real while
you are exploring. It is not what `itest` does — a transcript's writes are held in memory and never
reach the branch at all (see [A row a transcript writes](#a-row-a-transcript-writes)), which is a
stronger guarantee and the right one for a replay that is graded. Reach for a checkpoint when you
want the writes to land and then leave; reach for a transcript when you want them never to land.

---

## When a page refuses instead of rendering

The renderer names what it could not do, and the message is the useful part. Five shapes come up:

- **`unsupported: <construct>`** — the runtime does not model that function or component yet. This is
  not an error in your change and not something to work around by rewriting the page: read what it
  named, and if the part you edited is elsewhere on the page, `appian-dev check` is still a real
  answer about your expression's references (see `validation-checkpoint.md`).

  **If it named a FUNCTION, there is a file that answers it** — a hand-written answer in the world
  the page is rendered in, which turns the page back into a page and says in reviewable text which
  cell of it is fiction. See *The world a run is answered in* below. A COMPONENT has no such file;
  that one is a gap to report and work around on the server.
- **`the rule rule!X, which this resolver does not hold (it may exist on the server)`** — the
  branch's checkout is missing an object the page needs. Check it out again rather than treating it as a
  gap in the runtime.
- **`this store has no rows for record type <uuid>`** — a data problem, not a SAIL problem, and rarer
  than it used to be. The local renderer queries the branch's own `data/<scenario>/data.sqlite` store, whose
  tables are derived from `record-types/*.yaml` and created on the first render, so a record-backed
  page renders empty rather than refusing. This message means the store has no table for that record
  type at all — usually a record type checked out after the store was built, which a re-render
  migrates. Rows themselves arrive with `checkout_branch runtimeData=true`, or through the checkout
  screen's row fetch afterwards. Either way, do not rewrite a query that is correct.
- **`… is a <TYPE> page, and this runtime serves INTERFACE and ACTION pages`** — a
  limitation of the runtime, not of your change:

  ```
  error: request failed (status 501): {"error":"the page \"all-issues\" of site \"irm-issue-tracker\"
  is a RECORD_LIST page, and this runtime serves INTERFACE and ACTION pages: a RECORD_LIST page
  renders an object of another kind"}
  ```

  **Two of the nine page types render here: `INTERFACE` and `ACTION`.** Those are the two whose
  content *is* an expression the page points at — an interface, or a process model's start form. The
  other seven are assembled by the platform out of something the page does not carry, so there is
  nothing local to evaluate: `RECORD_LIST` is a record type's configured list view, `TEMPO_REPORT`
  and `TASK_REPORT` are reports, `PHQ_DASHBOARD` is a Process HQ dashboard, `DATA_FABRIC_INSIGHTS`
  and `PAGE_GROUP` point at no object at all, and `UNKNOWN` is a target kind the plugin build could
  not name. `sites.md` has the full table.

  This is narrower than it sounds. Measured over the 14 site files in the workspace on 2026-09-20,
  after re-downloading every project that day so the types are the plugin's: 67 pages, of which 52 are
  `INTERFACE` (16 nested in a group), 6 `PAGE_GROUP`, 3 `ACTION`, 3 `PHQ_DASHBOARD`, 2 `RECORD_LIST`
  and 1 `DATA_FABRIC_INSIGHTS`. **39 of the 67 render** — 12 are a type this runtime does not serve,
  and the other 16 are the nested ones, which it does not see at all (next paragraph but one).

  A page of an unserved type is reported as **not graded, naming its type** — never as a failure, and
  never as a pass. `appian-dev check` still answers for the objects those pages point at. For a
  `RECORD_LIST` page, `appian-dev test record-types` evaluates that record type's *gates* — its views,
  its related actions and its row-level security — which is a real answer about the record type but not
  about the list view itself: a list action's gate takes no row, and the local runtime does not build the
  list. To drive the grid locally, put an `a!gridField` over the record type on an `INTERFACE` page,
  which you can render.

  One consequence worth knowing: a `PAGE_GROUP`'s `children` are not read locally at all, so its
  child pages do not appear in the page list even when they are `INTERFACE` pages that would render.
  Reach them on the server, or render the child interface directly. Measured: **16 of the 67 pages**
  above are nested this way, in 6 groups across 3 projects, and all 16 are interfaces.

  **A page file downloaded before 2026-09-19 cannot be trusted about its type.** `children`,
  `titleExpr`, the nine-value enum and `targetTypeQname` all arrived in one plugin change on that
  date; before it, a page whose kind the plugin could not name was written as `type: INTERFACE`, and
  a page group was written as an INTERFACE page with **no `targetUuid`** and its children dropped. So
  an INTERFACE page carrying no target, or one whose target resolves to nothing in the branch, is
  usually a mislabel rather than a broken page — re-check the branch out before filing it as a
  finding.

  What that re-check bought, on 2026-09-20 over 12 workspace projects, since it is the size of the
  mislabel rather than an argument for it: 5 of the 12 site files changed. **6 page groups and their
  16 children** appeared where 6 targetless INTERFACE pages had been; **3 `PHQ_DASHBOARD` pages** were
  named as such instead of as interfaces pointing at a uuid no branch holds; and **23 pages got a
  `titleExpr`**, which is the whole explanation of every empty `name:` in the corpus — a page whose
  title is an expression reports no static name. The other 7 projects' site files were already right.
- **`this page has no account to render as`** (409), or from the CLI **`this run needs an account to
  evaluate as`** (exit 2) — **every local evaluation names an account**, and the requirement is checked
  up front rather than when something gets around to asking who is logged in. On a real Appian server
  nothing evaluates anonymously, so a local run with no account answers questions no server would have
  been asked; it is refused before a page is built or a branch read.

  At the bare prefix the name comes from the environments the branch is configured against: the
  username every configured environment **agrees on**, and nothing when they disagree or when there are
  none. A guessed identity would render the wrong page quietly, so each of those three states is
  refused with the one that applies named — no environment registered, an environment that records a
  host but no username, or two that name different people.

  Two fixes, and the second does not need the first: configure an environment (no password needed for
  local rendering — `appian-dev env <name> -add -host <host> -username <username>`), **or name the
  account directly** — `…/live/as/<user>` in the address, per *Rendering as somebody else* above, or
  `-user <account>` on `appian-dev eval`, `test` and `itest`. Either wins over the configuration, so
  it is also the answer when the configured account is not the one you want to test.

  **A process run as `-user` is refused unless the model's role map lets that account start it** (an
  initiator, viewer, manager, editor or administrator role, directly or through a group the branch's
  directory says it is in), as the site refuses the start. So a persona's process runs need that
  persona's group memberships (`appian-dev users -add-to`).

  **An `.itest` transcript is the one thing that can supply its own**, through its `user:` directive,
  so a branch whose transcripts all declare one replays with nothing configured. A transcript that
  declares none and a run with no `-user` is refused **against that file**, and the others still run.

### Seeding rows without a server

The store is `data/default/data.sqlite` — the directory is the **scenario**, and the file inside it is
`data.sqlite` for every one of them — an ordinary SQLite file whose tables are created from
`record-types/*.yaml` on the first render, **including for a record type you have never merged**, a
draft whose uuid is still a `local-…` id. So a greenfield application renders its pages before any
server has seen it; what it has is empty tables.

**Check the path before you read anything into an empty answer.** `sqlite3` **creates** a database at
a path that does not exist, so a typo — or the pre-scenario spelling, which put `default.sqlite`
directly under `data/` — answers a clean `0 rows` and no error at all, and leaves a 0-byte file behind. The run log names the file it
actually opened, as `rows default/data.sqlite: 16 record types, 122 rows` — compare that line against
the file you are querying rather than trusting the count.

Filling a lookup table by hand is what makes a dropdown testable:

```bash
sqlite3 data/default/data.sqlite "INSERT INTO IRM_ISSUE_TYPE (\"ID\", \"LABEL\", \"SORT_ORDER\", \"IS_ACTIVE\")
  VALUES (1, 'Hardware', 1, 1), (2, 'Software', 2, 1);"
```

The **table** is the record type's `tableName` (`IRM_ISSUE_TYPE`), and the **columns** depend on
whether the record type has ever been merged — which is exactly the distinction a greenfield branch
lives on either side of:

- **CheckedOut** record type: the columns are each field's `sourceFieldName`, the real database's
  UPPER_SNAKE_CASE names, because this file is meant to look like the database the application reads.
- **Draft** record type — never merged — has no `sourceFieldName` to read, since no server has
  created the column yet. The provisional column is a
  **prediction of the one the create will derive**, by the platform's own rule: `ISSUE_TYPE_ID` for a
  field named `issueTypeId`, not the camelCase name. So the columns are the same on both sides of the
  first merge, one insert serves the local store and the site alike, and rows seeded before a merge
  are still readable after it — the render that follows reports each field as a `map column` and
  changes no table. (`record-types.md` → "Column Names" for the derivation, why a create will not
  take a column name of your choosing, and the one case the prediction refuses: two field names that
  derive one column.)

A draft's **table** name is a prediction of the same kind, except that `new recordType` writes it
into the file, where you can read and change it (`ISSUE_LOG` for a record type named "Issue Log",
reproducing Appian's own `toSnakeCase` — UPPER snake case, and a run of capitals stays one word, so
"IRM Issue" is `IRM_ISSUE`), and the create reads `tableName` off the request. So the file is the
answer for both sides, and the rows you seed now are in the table the merge creates and the site
then reads.

Column types, all of which the store chooses and none of which are the source database's:

| Field type | SQLite type | Value |
|---|---|---|
| Text, User | `TEXT` | a User column holds the **username** |
| Number (Integer), Boolean | `INTEGER` | a Boolean is `0` / `1` |
| Date, Date and Time | `INTEGER` | **epoch milliseconds**, not a date string; a Date is that day's UTC midnight |
| Number (Decimal) | `REAL` | Appian's Decimal is a double, so a source `DECIMAL(p,s)`'s scale survives only as far as a double carries it |
| Group, Document | `INTEGER` | the object id |

A **custom** field gets no column at all, on either side, because the server computes it and stores
it nowhere — it reads back null.

Don't guess: `sqlite3 data/default/data.sqlite ".schema"` prints exactly what was created, and
`_devmcp_fields` is the field-to-column map the store reads — a table a person can look at, so leave
it alone unless you mean to. Re-render (`sail load … --fresh`) and the rows are there.

If a record type gets **no table**, the report says which and why, and the usual cause is that its
identifier field has no column — a custom identifier field, or an identifier that is not one of its
fields. A record type with no table refuses every query rather than answering from an empty one, so
that refusal is the message to read rather than a runtime gap.

**Rows as reviewable text, instead of into the binary.** A CSV at
`data/<scenario>/rows/<record-type-uuid>.csv` is that record type's rows, read **ahead of** the data
file's table for it — so writing one is also how to override captured rows, not only how to supply
missing ones. The header is the record type's **field** names (`dueDate`), not the UPPER_SNAKE column
names an `INSERT` takes; the file is named for the record type's uuid (`appian-dev uuid record-types/<file>.yaml`), which is
the identity the store is keyed by; a Boolean takes `true`/`false` or `1`/`0`; a Date is `2026-03-14` and a Date and Time
`2026-03-14 09:30:00`; and a **custom** field must not be a column, since the server computes it.

Prefer this to `sqlite3` for anything you want a reviewer to see: a `data.sqlite` does not diff and
does not merge, so nobody can check the premise of a test against the test, and two people editing one
world's rows have a binary conflict. It is also the **only** route to rows for a record type whose
`sourceType` is not DATABASE — `tableName` is null there, so no table exists anywhere to seed — and it
is the one artifact `extends:` inherits (see below). The cost, stated by the run: a record type whose
rows came from here does not **persist** a write, so a `-persist` run's writes to it last for that run
and no longer.

A file naming no record type the branch holds, and one whose header does not match the record type's
fields, are **errors** rather than skips — these rows are something a person sat down and wrote, so a
run that passed over them would report behaviour over data it silently did not load.

A row a **process run** writes stays IN MEMORY: it is visible to the rest of that run and the file
is left as it was, so running the same model twice is the same run twice. `appian-dev test -persist
process-models/<file>.yaml` merges the writes into the file instead, which makes a
Start → Write Records → End model the other way to seed a row — and the way that also proves the
model works. A run that wrote says how many rows it wrote and that they were not kept.

### Making a group gate answer true without a server

`a!isUserMemberOfGroup(loggedInUser(), cons!PREFIX_REVIEWER_GROUP)` is the commonest gate in a
record type's views and related actions and on a site page, and locally it answers **false for
every user** until somebody is in that group. False is also what a correctly-denied user gets, so
the gate reports `hidden` and reads as a deliberate answer — which means an application whose whole
role model is untested can look green.

**One command fixes it**, offline, with no id to read off anything:

```bash
appian-dev users                                        # who this branch holds, and their groups
appian-dev users -add-to "PREFIX Reviewers" basic.user  # the gate now reads true for basic.user
```

The group is named the way it is written, by its display name or its stored
`###GROUPS_…_NAME`, and both the platform's groups and **this branch's own, merged or not** can be
named — an unmerged group gets the same id here that a test run gives it. A username the directory
does not hold is refused rather than written: `user_profile` is joined on the way out, so such a row
is not a membership at all, it silently disappears and the gate stays false with no complaint.

**Every local run also says which groups are in the way, in two lines.** They are worth reading,
because one of the two is not something a membership fixes:

```
test: groups: the directory holds NO id for 1 of this branch's 4 groups (PREFIX Late Reviewers) — …
test: groups: NOBODY is in 3 of this branch's groups (PREFIX Administrators = 49, PREFIX Reviewers = 51, …) — …
```

- **No id** — the group is on the server and this branch's directory was fetched before it existed,
  or never. Nothing local can invent the right number, because the site already has one, and an
  invented one would *alias*: a row written against local 87 and read on a site whose 87 is another
  group resolves to a real, wrong group with no error anywhere. `checkout_branch runtimeData=true`
  reads it, along with the group's real members, which usually settles the second line too. This is
  the one case `users -add-to` refuses, and it says so.
- **Nobody in it** — the group resolves and holds no member, so every gate on it is still false.
  This is the state of every group on a branch checked out **without** `runtimeData`, and of a
  **draft** group always. `users -add-to` is the fix.

**A child group is a membership too**, written the same way: `users -add-to "<Parent>" "<Child>"`
nests the child, and `-remove-from` takes it out. `a!isUserMemberOfGroup` walks the nesting, so one
child under a parent covers every gate below it. A nesting that would make a group contain itself is
refused.

Then re-run and grade **both** sides, which is the whole point: `appian-dev test -row 1
record-types/PREFIX_Issue.yaml -user basic.user` for the user the gate admits, and again with a
`-user` it does not. A gate that reports `visible` for both is not a gate. The same pair through a
rendered page is two `sail` logins at two `/as/<user>` addresses — *Rendering as somebody else*,
above.

**A test membership you invented does not reach a server, and two different things keep it here.**
A member who is one of the stand-in accounts is reported unresolved and left alone in both
directions, since that account is on no site. A membership in one of this branch's own **unmerged**
groups is skipped as a whole group, since no site has a group with its uuid. What is *not* exempt is
a real person in a merged group: `push_data memberships=true` tells the server to add that row
(`security-patterns.md` → "Adding and Removing Members") — and to remove a member the site has that
the file does not, but only one this branch read from the site and took out.

---

## The world a run is answered in: `data/<scenario>/`

Three kinds of call reach outside the application, and this runtime cannot make any of them: a
**function** it has not implemented (a plugin's, or one of Appian's it has not reached yet), an
**integration**'s HTTP request, and the **smart service** an Execute Stored Procedure node runs. Each
is a *not run* by default, and for each there is a file that answers it. **No
download writes one of those files**: a mock is the developer's own statement of what something
outside the application would have said, so they live under `data/` beside the rows, never among the
objects, and a publish never uploads them.

**Any smart service's node is answered by the same file**: a plugin's, one this runtime has not reached
yet, or one it runs itself. The node's inputs are evaluated, an entry is selected, and its `returns:` are
written to the node's outputs, named as the node's own data tab names them. What no entry stands in for is
the service's **side effects**: a Write Records entry writes no row, an import inserts no rows and a PDF
tool creates no document, so a later node reading what it would have written finds it unchanged. That is
also the reason to write one for a service this runtime runs, such as Write Records or Send E-Mail: the
entry overrides the real run. With no entry that matches, a service this runtime runs runs as before, and
one it doesn't refuses the run with the entry to write.

A few node types aren't smart services and read no entry: flow control, the script task, the user input
task (a process case's `tasks:` entry answers it), the subprocess, and Call Integration (its
`integration-mocks/` file). `appian-dev check` reports an entry for one of them (`unconsulted-service`).
A plugin's *functions* are a different matter: `function-mocks.yaml` answers those.

A **world is a directory**, and everything a run is evaluated against is inside it:

```
data/
  default/                         # the world taken when nothing names one
    data.sqlite                    # the rows — Seeding rows without a server, above
    rows/<record-type-uuid>.csv    # authored rows, which OUTRANK that file's table
    function-mocks.yaml            # every function answer for this world, in one file
    integration-mocks/<Name>.yaml  # one file per integration, named for the integration
    smart-service-mocks.yaml       # every smart-service answer for this world, in one file
    scenario.yaml                  # optional: `description:` and `extends:`
  emptyDatabase/                   # a second world, selected by name
```

**One flag selects the whole world.** `appian-dev test -scenario emptyDatabase` reads that world's
rows *and* all three kinds of answer, so a case cannot query one world's rows and be answered by
another's mock. A rendered page takes the same selection as a path segment —
`…/live/in/emptyDatabase/as/<user>`. A name the branch does not hold **stops the run** and lists the
ones it holds; it never falls back, because a run that asked for `emptyDatabase`, silently got
`default` and reported a verdict would be describing a world nobody chose. Local only: `-on
<environment>` reaches a real Appian, which makes these calls itself.

**A new world takes the default world's people, not a fresh set of stand-ins.** Make the directory,
and the first run in it copies `default`'s `user_profile` and every membership with it — so
`loggedInUser()`, `user()` and every group gate answer the same in both, and what distinguishes the
worlds is the thing you made it for. The copy is per world: `appian-dev users -scenario <world>`
after that changes one world's people and leaves the other's alone. A branch whose `default` world has
no file yet gets the four stand-ins instead, which is what it would have been given anyway.

If you find `data/function-mocks/<name>.yaml`, `record-row-mocks/` or a `-fnscenario`/`-spscenario`
flag in anything, that is the layout before this one — four facilities under `data/` with four
different flags. A branch still carrying it is migrated in place on the first read.
`stored-procedure-mocks/` is the exception: its format was replaced, so it is **declined with a
reason** rather than renamed, and its answers are rewritten as `smart-service-mocks.yaml` entries.

### Answering a function

`unsupported: <function>` from a render, and a *not run* whose footer names
`data/<scenario>/function-mocks.yaml`, are both answered here. One file holds every function answer
in the world, because a function is not a design object — the same `a!executeStoredProcedureForQuery`
call is written in dozens of places across an application, so there is nothing to name a file after.
What a world names is the state the whole run sees at once; the function and its arguments are keys
inside it.

```yaml
# data/default/function-mocks.yaml
description: an empty staging database
answers:
  - function: a!executeStoredProcedureForQuery
    match:
      procedureName: '"sp_open_cases"'
    result: |-
      a!map(success: true, resultSets: {})
  - function: queryfile              # no match: — answers any call no narrower entry holds
    result: '"the document text"'
```

**Every value on both sides is an Appian expression, taken exactly as written** whatever YAML would
make of it. A Text carries its own quotes (`'"sp_open_cases"'`), a boolean is `true()` and not YAML's
`true`, an empty dictionary is `'{}'`, and anything with a comma or a colon in it wants the `|-` block
form. `match:` is a **subset** of the call's arguments — an all-digit key is a 1-based **position**,
anything else is a keyword, case-folded — and an exact match beats a subset, so a catch-all can sit in
the same file as the special case, in either order. Two entries matching equally well is an **error
naming both**, never a coin toss.

Two entries are **refused** rather than left to do nothing. One naming a function this runtime *does*
implement, because it could never be consulted. And one naming a function that declares callbacks —
`a!executeStoredProcedureOnSave` — because that answer belongs in `smart-service-mocks.yaml` keyed by
the service, where one entry serves both the function call and the node that runs the same service.

### Running one integration on its own

No process is needed to call an integration, and none to see what a web API answers:

```bash
appian-dev test -adhoc -on remote -input id=42 integrations/ACME_GetInvoice.yaml  # the SITE calls it
appian-dev test -live 'ACME Billing' integrations/ACME_GetInvoice.yaml              # this machine calls it
appian-dev eval -on remote 'rule!ACME_GetInvoice(id: 42)'                           # an expression, on the site
```

The first runs the merged integration on the site with the site's own credentials, and works for a web
API too (`web-apis/X.yaml`). The second runs the branch's copy here against the real endpoint, QUERY
integrations only, with credentials from your environment (below). The third evaluates on the site, so it
calls a QUERY integration the same way an interface would. A MODIFY integration is never called by
`-live`, and an expression cannot call one at all; on the site it runs where a write is allowed — a
Call Integration node, or a `saveInto`.

### Testing a web API

A web API stores no `test-cases:`. Its cases are a request file named for it, and `appian-dev test` runs
each of the file's `asserts:` as a case — offline, over the branch's copy, merged or not:

```yaml
# data/web-api-requests/ACME_GetCase.yaml — `http!request` is bound to this
description: an existing case, as the portal asks for it
path: /suite/webapi/acme-case
queryParameters:            # lists of name/value pairs; every value is text
  - name: id
    value: "42"
headers:
  - name: Content-Type
    value: application/json
body: |-                    # a block: an unquoted JSON object would be a YAML mapping
  {"note": "seen"}
asserts:                    # test!output is the web API's a!httpResponse
  - expression: test!output.statusCode = 200
    why: case 42 is seeded, so this is the success arm
  - expression: a!fromJson(test!output.body).id = 42
```

- With no request file the web API is *not run*, naming the file to write; a file with no `asserts:` is a
  pass that claims nothing, and prints what the web API answered.
- **It runs as `-user`.** The file has no `user:` key, so a web API that checks its caller is tested once
  per account by running `test -user <account>` for each.
- **A web API that writes does not run locally.** With `a!writeRecords` and its `a!httpResponse` in
  `onSuccess`, nothing is written and every claim on `test!output` is an error ("Cannot index property
  'statusCode' of type Text into type Reaction Tree"). Test the rules that build the rows and the response
  on their own.
- **On the site**, after the merge, `appian-dev test -adhoc -on remote web-apis/ACME_GetCase.yaml`
  evaluates the merged web API as the account the session signs in as. That is not an HTTP call: a real
  caller authenticates with an API key's service account, which only the developer can create, so ask
  for the call — or the key — rather than widening the web API's role map to test it.

### Answering an integration

One file per integration, matched by **file name alone**. That is deliberate: renaming the integration
makes its mock stop applying *loudly*, rather than going on answering for an endpoint that has been
repointed. Inside the file, named situations and a `default:` saying which one a run takes — a file
holding exactly one needs no `default:`.

```yaml
# data/default/integration-mocks/IRM_PostIssue.yaml
default: created
scenarios:
  - name: created
    statusCode: 201
    headers:
      - name: Content-Type
        value: application/json
    body: |
      {"id": 4711, "state": "OPEN"}
  - name: rejected
    statusCode: 409
    body: '{"error": "an issue with that key exists"}'
  - name: unreachable
    noResponse: true
```

The body is **text**, parsed by the integration's own `responseBodyParsing` — which is what makes a
mock a test of the integration's configuration and not only of the flow, since a CONVERT_JSON
integration hands the flow a Dictionary and a RETURN_RAW one hands it a Text from the same characters.
There is no `success:` key: whether a response is a success is the *integration's* decision, so write
the status code that produces the path you want. `noResponse: true` is the third outcome and the one a
stub cannot express — a connection refused or a timeout leaves `Result` a bare null rather than an
HttpResponse, so a flow reading `ac!Result.statusCode` behaves differently there.

One file answers a Call Integration **node**, and a `rule!SomeIntegration(…)` call anywhere it is made:
in an expression rule's or an interface's test, a rendered page, `eval`, and inside a process run — a
script task's output, a node input, a gateway condition or a variable's default that calls the
integration, directly or through a rule.

### Calling the real endpoint instead: `-live`

`-live <connected system>` makes that system's **QUERY** integrations call their real endpoints, and
is on `test`, `eval`, `itest` and `serve`. It is repeatable and names the connected system as the
designer spells it:

```bash
appian-dev eval -live 'ACME Billing' 'rule!ACME_invoiceTotal(42)'
appian-dev test -live 'ACME Billing' integrations/
appian-dev itest -live 'ACME Billing' -remember -update itests/issue-dashboard.itest
```

Three things must all be true before a call leaves the machine, and none of them is a setting you can
leave behind:

- **The system is named on the command line.** Nothing persists — no branch file, no config key — so
  the next run over the same branch is mocked again. A run that named one says so in its first line
  of output, which is how a transcript or a CI log shows whether it reached the internet.
- **The integration's usage is QUERY.** A **MODIFY** integration is never called however it was
  named: naming a system live is consent to *read* somebody's data.
- **No scenario is named for that integration.** A `-scenario` whose world holds a file for it is you
  choosing that answer, so the file still wins.

**Credentials never come from the download**, which does not carry them. Each secret property is read
from `APPIAN_CS_<SYSTEM>_<KEY>` — name and property key upper-cased, every run of other characters one
underscore, a camel-case boundary in the key one too, so `ACME Billing` / `apiKeyValue` is
`APPIAN_CS_ACME_BILLING_API_KEY_VALUE` — and then from a macOS keychain generic password with service
`appian-connected-system` and account `<system>/<key>`. A call with neither is **refused** naming both
places, rather than attempted without one.

A request this runtime cannot build the way the server would is refused rather than approximated,
because a near-enough request still reaches somebody's real system: an integration carrying a request
body, an authentication type not implemented locally, a value the download cannot yet spell, a
response past the size the server reads. Each refusal names the way forward.

`-remember` keeps what came back, as a scenario in that integration's mock file named for the status
it returned. Where there was **no file** this creates one and makes that scenario its `default:`, so
the next run answers from the branch and reaches nothing — which is the point: go live once, then run
offline. Where the file **already exists** the scenario is appended and the file's own `default:` goes
on answering, so adopting the recording is an edit you make and a reading somebody else is looking at
does not move under them. A name the file already holds is never overwritten. Header values carrying
credentials are masked, and the run reports every file it wrote as a change it made to the branch.

`-remember` without `-live` is refused, and both are refused beside `itest -on`/`-against`: the file
would be written into a temporary copy and removed with it, and in a two-state run the first side's
recording is what the second side would read. `test -on <environment>` takes neither — Appian calls
its own connected systems there, with its own credentials.

### Answering a smart service

A smart service has no file of its own, because what is mocked is not an object in the branch — the
service is Appian's. One file per world, each entry naming the service by the key its
**implementation** is registered under, so one entry answers every node in the application that runs
it.

**One activity class is answerable this way today**: `internal3.execute_stored_procedure`, which is
the Execute Stored Procedure node and `a!executeStoredProcedureOnSave` both. Every other node type
either runs for real — this runtime implements it, and the write lands in the world's own rows — or
refuses, because this runtime cannot run that type at all; either way an entry for it is selected by
nothing, and `check` says so rather than leaving a file that looks answered.

```yaml
# data/default/smart-service-mocks.yaml
answers:
  - service: internal3.execute_stored_procedure
    match:
      ProcedureName: '"sp_add_note"'
    returns:
      ResultSets:
        - '{ a!map(noteId: 7) }'
  - service: internal3.execute_stored_procedure
    match:
      ProcedureName: '"sp_timeout"'
    error: '"Query timed out"'
```

`returns:` names the service's **own outputs** — the names a node's `saveInto` reads, so `ResultSets`
and not `resultSets` — and an entry naming none succeeds with every output empty, which is all most
nodes need. `error:` is the other arm and is **never written beside `returns:`**: its presence *is* the
failure, and the outputs that report one are this runtime's to set. An output delivered as a list takes
a YAML list, one entry per element, because an Appian list literal does not nest (`{{1,2},{3,4}}` is
`{1,2,3,4}` here and on the server, so no single expression could spell one). A digit key in `match:`
is refused here, unlike a function's: every ACP has a name, so a position would name nothing.

**A mocked write changes no data.** The procedure's own INSERTs and UPDATEs do not happen, so a node
downstream that queries what it would have written reads the world's rows as they were. The run says so
in its approximations; there is nothing else available.

### What happens with no answer

| | With no answer written |
|---|---|
| Function | the call refuses, the case is **not run**, and the footer names the file and `-scenario` |
| Integration | **not run**, naming the integration and the path to write |
| Stored procedure (the one mockable smart service) | the run **refuses** and prints the entry to paste |

**None of the three is ever a pass, and none is ever a failure.** That is what makes the verdicts worth
trusting: an unanswerable call is this runtime's gap, not a defect in the application. In particular an
unmocked integration is *not* given the error branch a real failed call would take — a model that
completed down its error path reads as a model that works. The smart service is one step stronger than
the integration for one reason: an HTTP call has a shape to synthesize an answer from, and a stored
procedure is a hundred lines of SQL on a database only the site can reach, so a mocked failure would
send a model down an error path a real site never took.

A **served** page is the one attended case. A Call Integration node with no mock **pauses**, and the
pause is answerable in the browser at the address the click came from. A function call has no such
form — it refuses at the call, and a world file edited while the server is up takes effect on the next
`appian-dev restart`.

### One world built on another

A world may hold a `scenario.yaml` naming a base, which is how "everything `default` does, except the
one thing this is about" gets written down once:

```yaml
# data/procedureTimesOut/scenario.yaml
description: default, except that the note procedure times out
extends: default
```

Three grains, and they are not the same:

- **`rows/`** layers whole-directory: the nearest world in the chain that has one supplies all of it.
- **The mock files** layer **per entry**, nearest first — so a derived world overrides the one answer it
  is about and inherits every other.
- **`data.sqlite` cannot layer at all.** It is derived state, created empty in whichever world is being
  rendered, so a world that `extends:` another starts with **no database rows of its own**. Express the
  rows a derived world needs as `rows/*.csv` in the base, where they are inherited — and reviewable.

A base the branch does not hold, and a cycle, both refuse. An unknown key in `scenario.yaml` is refused
too, rather than read as a world with no base: `extend: default` is the typo a person makes.

### `check` reads all of this

`appian-dev check` walks **every** world in the branch — the only reader that ever sees more than the one
a run selected, so a world written ahead of the run that will select it is graded before anything selects
it. An unreadable `scenario.yaml`, a bad `extends:`, a cycle, a mock file that does not parse, and a
`rows/` file naming a record type the branch does not hold are **errors**, and so is a row file whose header
or cells a run's load refuses (`rows-shape`, every bad cell at once). A mock naming no integration is
a **warning**: nothing refuses, the file is simply never read, and a mock written beside an integration
about to be checked out is a real shape. So are, in a row file you authored, a many-to-one key with no row behind it in
the related record type's rows (`rows-foreign-key`) and a user naming nobody in the world's directory
(`rows-user`): both load, and a run's relationship or `user()` then reads nothing for that row. Downloaded rows
are the site's and are not judged.

**`appian-dev test -h mocks` is the full account**, including the parts this section compresses.

---

## Pinning the walk: `appian-dev itest`

A sail session proves the change works now. A **transcript** makes it prove that again on every later
edit, and it costs almost nothing to run: the pages are rendered by the `itest` process itself on a
loopback port, so there is no server to start, no environment and no password.

Write the transcript once you have a walk worth keeping — usually right after the sail session that
found the bug, using the same commands.

### The format

A file under `itests/`, extension `.itest`. Comments, optional directives, then the commands you
typed with a `$ ` prompt and the answer each one gave.

```
# The issue dashboard loads, and the state filter narrows its grid.
user: basic.user

$ sail load irm-issue-tracker issue-dashboard
status: ok
site: irm-issue-tracker
page: issue-dashboard
options:
  - verb: display
    value: "Open Issues\n0"
  - label: Issue State
    verb: indexes
    ref: Issue State
    group: Issues
  - label: Issues
    verb: grid
    value: "Title, State, Owner | no rows"
    ref: Issues

# Narrowing by state re-queries the grid.
$ sail interact irm-issue-tracker "Issue State" 1
...
```

**There is no assertion language: the expectation is the recording.** You do not write the answers.
Write the `$ …` command lines, leave the answers out, then:

```bash
appian-dev itest -update itests/issue-dashboard.itest
```

`-update` fills in each command's answer, keeping your comments and your directives. Run it again
with no flag and it compares.

```bash
appian-dev itest                                  # every transcript in the branch
appian-dev itest itests/issue-dashboard.itest    # one
appian-dev itest -update                          # re-record after an intentional change
```

### The directives: the environment a recording was taken in

Four keys you write, each at most once, above the first command, in any order. A misspelled one is
**refused** rather than ignored — a directive that silently did nothing would render a whole file in
the wrong account, locale or zone and then pass. Two more, `sail:` and `projection:`, are written
*for* you by `-update` and pin nothing; they are below.

```
user: basic.user
locale: de
timezone: America/Los_Angeles
now: 2026-01-15T09:00:00-05:00
```

| Key | What it pins | Default when absent |
|---|---|---|
| `user:` | the account every page renders as | `-user` on the command line, else the configured environments' agreed username — and the file is **refused** when there is none |
| `locale:` | the locale dates, times and numbers render in | `en_US` |
| `timezone:` | the session time zone | GMT |
| `now:` | the instant the whole file is evaluated at | the real clock |

**`now:` is what makes a transcript over a date permanent.** A recording is a golden file, and a
golden file whose expected answer depends on today's date is not golden — a page showing an SLA
countdown, a `today()` comparison or a "due in 3 days" column starts differing on a day nobody
touched it. Pin the clock and it never does.

Three spellings, and they are **the same three `appian-dev test -now` and `appian-dev eval -now`
take**, so a clock written for one surface is accepted by the other:

| Written as | Example | Which instant |
|---|---|---|
| a date and time | `now: 2026-01-15 09:00:00` | that clock face in the zone `timezone:` declares, GMT when it declares none |
| a date | `now: 2026-01-15` | that day's **midnight** in the same zone |
| an RFC 3339 instant | `now: 2026-01-15T09:00:00-05:00`, or `2026-01-15T14:00:00Z` | the moment the offset names, rendered in the file's zone |

A bare date is a real midnight and not a guess, because the zone the file declares is what decides
which one — west of GMT the midnight of the 15th is the previous day's page, which is why the date
form reads in the file's zone rather than in UTC. One instant covers the whole file, so a transcript
that pins the clock cannot observe time passing between its steps.

Two things about the pair that are Appian's behaviour and not this runtime's, and are worth knowing
before you read a diff as a bug:

- `now()` renders in the session zone, so `timezone: America/Los_Angeles` over
  `now: 2026-01-15T04:00:00Z` shows `1/14/2026 8:00 PM PST`.
- `today()` does **not** move with the zone. It is the UTC date of the instant, so the same page
  reads `1/15/2026` as today beside that `1/14/2026` moment.

An unsupported locale or zone is refused when the transcript is about to be driven, with the reason
the expression runtime gives — and it is **that file's** finding: the rest of the run carries on.

### The two directives `-update` writes for you

`sail:` and `projection:` are provenance and pin nothing. Leave them alone; `-update` keeps them
current.

- **`sail:`** names the sail the answers came from. sail is another team's binary on its own release
  cadence, so a replay under a newer one reports the difference as a **note** beside the diffs rather
  than letting that release read as your branch's change. A sail built from source calls itself `dev`,
  which names no build, so between two of those the note has nothing to see.
- **`projection:`** is appian-dev's own half of the same thing: a fingerprint of the rules this build
  writes a recording down by — which keys it drops, what order it puts them in. Those rules do change,
  and when they do **every recording in every suite** is rewritten at once with the same sail at both
  ends, which reads exactly like a branch that broke everywhere. A replay whose fingerprint does not
  match says so, names `-update`, and leaves the verdicts alone. It cannot do more than that: the file
  holds the projected *text* and not the answer it was made from, so there is nothing left to
  re-derive, and a step recorded under rules this build no longer has asserts nothing until it is
  recorded again. Re-record and read the diff.

### A row a transcript writes

A record write a transcript makes is kept **in memory**, and the branch's `data/default/data.sqlite` is
left as it was — the same default `appian-dev test` has. That is what makes a transcript that drives
a create form replayable: a write that persisted would be recorded against one row count and then
answer a larger one on every later run, reporting a difference nobody made. The write is real
*inside* the transcript, so the page after the click, and a grid on the next page, both see the
row — and it is gone for the next transcript, which is rendered over the branch as it stands on
disk. A file therefore answers the same thing named on the command line as it does in a run of the
whole branch.

`-persist` keeps it instead, which is what the appian-dev web UI's own page rendering does. Use it to
seed a branch by driving its create forms; do not use it on a run whose answers are being compared.
Passing both `-persist` and `-transient` is refused rather than resolved by precedence.

### And the process a submit starts is not journalled

Nothing is added to `data/process-runs/`, and a submit that starts a process therefore reports **no
process id**. That is deliberate rather than a gap: the id is the run journal's, minted from a counter
kept in the branch, so a recorded answer carrying one would differ from itself on the very next run of
the same file — which is exactly what it did before 2026-09-29. If you are looking at a transcript
whose recording holds a `processId:` line, or a `viewStaleReason` naming a process number, re-record
it; those lines cannot be reproduced and never could.

What the process **did** is in the run's own log, printed as the transcript runs. It is not in a file
afterwards, which is the one thing this costs: `-persist` keeps the journal as well as the rows, and
gives up replayability with them.

### The process state is a transcript's own too

A started process is recorded — the `_devmcp_process_instance` row, plus a task row for each pause,
which is what makes a paused run something a later step can open. Those rows are written **into a
directory of the transcript's own** and thrown away with it, so the branch's process state comes away
from a run exactly as it was, and the id a run is addressed by starts at 1 on every replay. A
transcript asserting a **task list** is therefore replayable. (Before 2026-09-30 it was not: those
rows went into the branch, and replaying a 17-transcript suite moved that table from 15 rows to 33.)

The cost of that isolation, and it is worth knowing before you go looking: a transcript can only reach
a process **it started**. A run left paused in the branch by an earlier `-persist` run, or by the
running server, is not in a transcript's task list and its id answers 404 there. That is the right way
round — a task list that included the branch's history would answer differently depending on who ran
the branch last — but it means seeding a paused task for a transcript to find does not work. Have the
transcript start the process itself.

### Reading the report

| Verdict | Meaning |
|---|---|
| **ok** | The command answered its recording. |
| **differs** | It answered something else, with a unified diff. |
| **broke** | The command failed rather than answering — no such page, no such component, the renderer refusing. Reported with sail's own message and never diffed. |
| **NOT RECORDED** | A command with no recorded answer, which is a **failure**. A command asserting nothing that has run green for a week is worse than one that never ran. |
| parse failure | The transcript does not parse. |

Steps after the one that stopped a transcript are **not run**: a transcript is a session, so once a
page is not what it was, the rest would compare against a page that never existed.

When a step broke, `-update` writes **as far as it got** and says so (`rewritten in part: …`), so
recording a new transcript costs one pass per broken command rather than one per step. It writes
nothing at all in one case: when the broken step, or one under it, still holds an answer from an
earlier session. Keeping that beside this run's answers above it would leave a file half from each —
a transcript asserting a session that never ran — so those steps read **not written** and the file
is left untouched. Either way a break is still a failure and the exit code still says so.

Exit 0 when everything matched, 1 for a difference, a break, a missing recording or a parse failure,
2 if `itest` could not run at all, including sail not being installed.

### The same walk over two states

A recording answers "did this change?". `-against` answers "**what** did this change?" — the same
transcripts replayed over two states of the application, with the difference between the two runs
reported instead of either one's comparison with the recordings.

```bash
appian-dev itest -against merge-base     # what this branch changed about its pages
appian-dev itest -against branch:web     # how its pages differ from another branch's
appian-dev itest -on merge-base          # the checked-out state alone, against the recordings
```

`-on` is the state whose pages are rendered: `local` (this branch's files, the default),
`merge-base` (its checked-out state), or `branch:<name>` (another branch's files as they stand
there). The last two are read from a temporary copy `itest` makes and removes, so nothing writes into
a state that is not this branch's. Whichever state the pages come from, **the transcripts are always
this branch's** — the question is what your walk answers over those files.

`-against` names the *second* state. It is the minus side and `-on` is the plus, the direction
`appian-dev diff` reads in, so `-against merge-base` reads as what this branch changed:

```
itests/issue-dashboard.itest:8: differs: sail interact irm-issue-tracker "Issue State" 2
  the recording matches merge-base, so local is where this moved
--- merge-base
+++ local
@@ -14,3 +14,3 @@
  label: Issues
-     value: "3"
+     value: "4"
1 transcript, 3 commands: 1 differed, 2 same.
Compared merge-base (-) with local (+).
```

The recording is still a third reading, and it is the useful one: where the two states differ, the
report says which of them the recording matches, which is what turns "these two disagree" into "this
one moved". Where the two states agree and the recording matches **neither**, that is said too —
otherwise it reads as "both states are fine" when the transcript itself is behind both.

**A difference is exit 0**, for the reason `appian-dev diff` exits 0 over one: the comparison was
made, and what it found is the answer to the question you asked. Exit 1 is a command that could not
be compared at all — it broke on one side, or the transcript does not parse.

Two caveats the report prints for you rather than leaving you to know:

- A merge base with no stored copy for some objects holds this branch's **working file** for those, so
  a page that uses one is rendered from the branch's own design under the merge base's name. With
  nothing stored at all the run is refused rather than answered.
- Another branch's copy carries **that branch's own `data/`**, so a grid that differs may differ by
  rows rather than by design.

An environment is not a state either flag takes, and this is a design decision rather than a gap: the
pages here are rendered by the `itest` process on a loopback port, and a live site renders as whoever
logged in — so a transcript's `user:` line could not be honoured against one, and every recording
would be a single account's. Use `appian-dev test -on <environment>` for an environment's own verdicts
over a branch's objects, or log sail in yourself and drive its pages by hand.

`-update` writes *this branch's* expectations, so it needs exactly one state and that state has to be
this branch's: with `-on merge-base`, or with `-against`, it is refused rather than given a rule for
deciding what to write. `-persist` is refused outside `-on local` for the same kind of reason — in a
copy the rows go into a directory that is removed, and in a two-run comparison they would make one
side depend on how many times you have run the command.

### Writing one worth having

- **Record the walk that found the bug**, not a tour of the application. A transcript that loads a
  page and asserts it loaded is a smoke test; one that filters a grid and asserts the row count
  moved is a regression test.
- **One session per file, named for what it establishes** — `issue-dashboard.itest`,
  `reassignment-writes-history.itest`. A transcript stops at the first difference, so unrelated
  assertions in one file hide behind each other.
- **Comment the intent above each command.** The recording says what happened; the comment says what
  you meant, and that is what a later reader needs when a diff appears.
- **A `differs` after an intentional change is not a failure to work around.** Read the diff, confirm
  it is the change you made, then `-update`. Re-recording without reading the diff is how a
  transcript stops being evidence.
- **What is recorded is a projection of `sail --json`**, not the prose sail prints. Component ids and
  the UI tree are dropped, because ids are positional and inserting one component would renumber
  every one after it. So do not expect the file to look like your terminal.

---

## What `sail` cannot reach

- **An expression rule that is not on a page.** `appian-dev check` says whether its references
  resolve. For its *result*, the rule's `test-cases` are in its file and `appian-dev test <path>`
  runs them against the file on disk. Add `-on remote` for the environment's own copy, which is
  the answer when a case comes back *not run*. The environment runs the copy it holds, not your
  file, so a file with unmerged edits is refused there: merge first to test the edits remotely.
  - **A rule with no cases, or one you have just written**, needs no case and no server:
    `appian-dev test -input zip=02142 expression-rules/<file>.yaml` runs it **locally** with the
    values you name, and the verdict line says what it answered. A value of a type no literal
    spells — a Date, a record — takes the `=` expression form (`-input 'd==date(2026, 1, 31)'`).
    This is the only way to run an **unmerged draft**: the server has no copy of one.
  - **A case whose answer depends on the date** needs `-now`, which pins the instant the whole run
    evaluates at: `appian-dev test -now 2026-01-31 expression-rules/<file>.yaml`. Without it a rule
    comparing a stored date to `today()` passes only while the fixture is in the future, and an
    expected output that is itself a date cannot be written at all. `-timezone` (an IANA id) and
    `-locale` (a language tag such as `de`) pin the other two axes, and all three reach a rendered
    page and its visibility guard as well as a stored case. They are refused with `-on remote`,
    where the server's own clock is the one that answers.
  - **To see what a passing case actually produced**, `-print`. It prints the value beside each
    verdict — a pass otherwise prints no value anywhere, and the alternative was writing a
    deliberately wrong `expectedOutput` and reading the value out of the failure message.
- **A process model** — but only `sail` cannot reach it. `sail` drives the start form and the
  interface a User Input Task renders, which is usually where the bug is; to run the *model*,
  `appian-dev test process-models/<file>.yaml` — naming a model EVALUATES it, since it stores no
  test case — which runs **locally** with `-input` naming the
  process variables — and a record-typed one needs the `=` expression form, since a start form's
  parameter is usually a record and no literal spells one (`process-models.md` has the spelling).
  Reaching an End node passes, running out of flow with no End node reached fails,
  and both a model that stops for a person and a node this runtime cannot execute come back *not
  run*. Its writes stay **in memory**, so the branch's `data/default/data.sqlite` is left as it was and
  running the model again is the same run again; `-persist` merges them into the file instead, which
  is what leaves a record there for the next command and for the next page render. Add `-on remote` when the local
  answer is *not run* and you need one anyway — that **starts a real process** on the server, which
  writes data, so know what the model does first.
- **A record type's own gates, over a row you choose.** Its views' and related actions'
  `visibilityExpr`, its row-level security rules, and the context each action would hand the process it
  starts. `sail` reaches those only through a rendered record page, and only for whichever **row** that
  page happened to be about — the **user** it can name, with `/as/<user>` on its login address.
  `appian-dev test record-types/<file>.yaml` answers all of them at once over one row, with `-row`
  naming it and `-user` naming who is asking. **A hidden view is a `pass`** — the verdict
  says the gate was answered, not that it opened — so run it as an admitted user and as an excluded
  one and compare. A row the security rules exclude is reported once and the gates are not evaluated.
  Local only: the plugin's test route cannot answer it.
- **A portal's pages, as the account the portal itself names.** `appian-dev test
  portals/<file>.yaml` reads every page twice over, the same two readings a site's page gets — the
  page's visibility, then the interface it shows — but **not as `-user`**: a portal is opened by
  somebody with no Appian account, so its pages evaluate as the `serviceAccountUuid` its own file
  carries, and no flag on the command changes that. Every rendered page says which account it
  rendered as. That makes a hidden page a *stronger* reading than a site's: a portal has one
  identity and every visitor is it, so a page hidden from the service account is hidden from
  everybody — still a `pass`, because the gate was answered. A portal whose account does not
  resolve — never published, so the file carries none, or one this branch's identity directory does
  not hold — is **not run over the whole object**, deliberately: reading its pages as the run's own
  user would answer every membership guard in them under an account none of them was written for,
  and the pages would render. Not graded: the portal's role map in `security.yaml`, which is who may *edit*
  it rather than a runtime gate; its published address, which the publish service mints and no
  download carries; and whether the account is really a service account, which nothing local can
  tell. A page calling something a published portal would not support is reported in the run's
  **log**, not as a case — Appian's own answer to one is design-time advice that gates no publish.
  Local only. `appian-dev test -h portals` is the full account.
- **Anything outside the application: an integration's endpoint, a stored procedure, a plugin's
  function.** Nothing local can call any of them, and on a `sail` render the
  consequence is visible — a page whose one grid calls an unimplemented function serves as an error
  where the server serves a page, and every other reading you could have taken from it goes with it.
  Each of the three has a file in the branch that answers it, under `data/<scenario>/`; writing one is
  *The world a run is answered in*, above. A Call Integration node on a served page is the one that
  does not need a file first — it **pauses**, answerable in the browser. Any **smart-service
  node** — a plugin's included — is answered from `smart-service-mocks.yaml` (its outputs only: the
  service's side effects do not happen).
- **The server's live record rows.** What the renderer reads is the branch's own `data/<scenario>/data.sqlite`
  store — a copy, taken when the rows were checked out, that a change on the server does not update.
  That is why a page can render correctly and empty, and why it can disagree with the site: before
  concluding the query is wrong, check whether the store has rows and how old they are.
  `branch_status data=true` answers exactly that, per record type. Making the site match the store,
  or reading the site's rows directly, is the `appian-server` skill.

An interface with rule inputs and no page of its own is answered by
`appian-dev test -input label='Server down' interfaces/<file>.yaml`, which evaluates it locally in
interface mode over the values you name and reports the tree it built. To *drive* it — fill its fields,
press its buttons — open it by itself with `sail preview` (*One interface by itself*, above), with no
site page to put it on. The interface sandbox in the web interface is faster still for a small
component — a person types an expression there and watches it re-evaluate.

---

## What a `test` pass is worth

Two clauses in the summary line qualify the passes above them, and both are there because a green
count is the easiest thing in this toolchain to over-read.

```
93 objects, 100 cases: 1 failed, 4 errors, 18 passed, 77 not run;
18 passes asserted only that the object does not error;
11 objects hold a component no case drew; 71 objects had no case to run
```

- **"asserted only that the object does not error"** counts the cases holding **neither an
  `expectedOutput` nor a `resultAssertion`** — those are the two keys that compare anything, and a
  case with either one is a real test. Such a case passes on the platform's own `NO_ERRORS` shape: it
  establishes that the object evaluated and nothing else. It is worth having — an interface that
  raises is a real finding — but it is not a test of what the object answered. Give the case an
  `expectedOutput` and the clause shrinks.

  **This clause is the majority of the stored cases, not an edge.** Across 15 downloaded
  applications, 2,097 of 3,396 stored cases assert nothing at all. So on an application you did not
  write, read this clause before the pass count: most of the green is "it ran".

  **`-on remote` alone cannot tell you any of this.** Appian grades a case inside itself and answers
  a status, so a site reports a bare `pass` for a case that compared nothing. The clause, and the
  per-case "no assertion" note, are the LOCAL run's reading. `-on both` gets both and takes the
  worse of the two verdicts, which is the one to use when the question is whether the green means
  anything.

- **A misspelled assertion key is an `error`, not a pass** — verdict `ASSERTION_UNREADABLE`. A case
  that compared nothing *and* holds a key the shape layer rejects (`expectedValue` where
  `expectedOutput` was meant, say) asserted nothing, because no code reads that key; reporting it as a
  pass would have said the opposite. `appian-dev check` on the same file gives the same finding at the
  same position, so that is the faster way to see what the key should have been. A shape error beside
  a *working* assertion is left alone: that assertion really passed, and the file's own problems are
  `check`'s to report.
- **"holds a component no case drew"** is listed per object, one line per component:

  ```
  interfaces/IssueForm.yaml:34: no case drew a!sectionLayout_v1 (14 components inside):
      its showWhen answered false in every case that ran
  ```

  A `showWhen` that is false for every case's inputs, or a branch no case's inputs took, means the
  components inside it were never evaluated — so a bug in them passes, and the verdict says `pass`
  about a component nothing looked at. The position is the component's line **in the file**, and the
  count in brackets is how many components are inside it, which is how to judge what the pass missed.
  The fix is another case whose inputs open it: `-case` names one, and the note is computed across
  **every** case the run executed, so a component one case draws is not listed.

  Components no input could reach — a grid's `columns`, which only rows force — are not listed, since
  no case you write would close them. Nor is an object nothing ran at all; its `not run` verdict
  already says so.
