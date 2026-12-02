# The `appian-dev` Verbs, Merging, and Drift

Lookup material: read the section you need, not the file. List the headings first —
`grep -n '^##' branch-and-cli.md` — and then that section. A verb's own `appian-dev <verb> -h` is
the first place to look; what is here is what the help text cannot say.

What a branch and an object file are, creating objects, and naming instead of uuids are in
[branch-basics.md](branch-basics.md), which is read before the first edit.

## Table of Contents

- [A Branch's Identity](#a-branchs-identity)
  - [A branch from a branch](#a-branch-from-a-branch)
  - [Where a child merges to](#where-a-child-merges-to)
- [The `appian-dev` Verbs](#the-appian-dev-verbs)
  - [The setup flags, which are mostly not yours to pass](#the-setup-flags-which-are-mostly-not-yours-to-pass)
  - [`check` — does it hold together](#check--does-it-hold-together)
  - [`lint` — what the designer would have said](#lint--what-the-designer-would-have-said)
  - [`test` — the object's own stored cases, and the kinds that store none](#test--the-objects-own-stored-cases-and-the-kinds-that-store-none)
  - [`eval` — one expression, with no object to put it in](#eval--one-expression-with-no-object-to-put-it-in)
  - [`fmt` — canonical form](#fmt--canonical-form)
  - [`itest` — a recorded sail session](#itest--a-recorded-sail-session)
  - [`coverage` — what the recorded runs reach](#coverage--what-the-recorded-runs-reach)
  - [`tour` — will the handover work](#tour--will-the-handover-work)
  - [`support` — the applications this branch depends on](#support--the-applications-this-branch-depends-on)
- [Merging, Conflicts, and Drift](#merging-conflicts-and-drift)
  - [Where a merge goes](#where-a-merge-goes)
  - [Working out who changed what](#working-out-who-changed-what)
  - [Which side you are comparing with](#which-side-you-are-comparing-with)
  - [Rebasing: advancing the merge base](#rebasing-advancing-the-merge-base)
  - [Resolving a conflict](#resolving-a-conflict)
  - [Working in a branch with markers in it](#working-in-a-branch-with-markers-in-it)
- [Non-Obvious Behaviors](#non-obvious-behaviors)
  - [Process models](#process-models)
  - [Record type relationships](#record-type-relationships)
  - [Querying with relationships](#querying-with-relationships)
  - [Record type sub-objects](#record-type-sub-objects)
  - [Connected systems and integrations](#connected-systems-and-integrations)
  - [Connected system secrets](#connected-system-secrets)
  - [Driving a page](#driving-a-page)
- [Error Patterns](#error-patterns)
- [When Something Cannot Be Done Here](#when-something-cannot-be-done-here)

---

## A Branch's Identity

Every branch says what it is, in its own directory:

```yaml
# .devmcp/branch.yaml
schema: 1
name: Fix scoring
description: Closed issues should score 0.
origin:
    kind: environment          # or: kind: branch
    environment: MattCP 8
    applicationUuid: _a-0000f039-…
```

The file — not this installation's configuration — is authoritative, which is why a directory that
is copied, moved, zipped or committed to git is still a branch rather than an orphan. It is safe to
edit by hand and safe to commit. `.devmcp/merge-base/` beside it is **not**: it is a second copy of
every object, and a reviewer would see every change twice.

`appian-dev branch` reads and writes it. Worth one call at the start of a task, because the origin
is the side `origin` names in every comparison — see Which side you are comparing with:

```bash
appian-dev branch                                        # this branch
appian-dev branch list                                   # every branch this installation knows
appian-dev branch describe -description "Stop closed issues scoring."
appian-dev branch adopt                                  # a directory checked out before the file existed
```

A branch with no `description` yet is the ordinary state of a new one, not a fault — but it is
worth writing, because two directories holding the same application are told apart by nothing else.
An **unreadable** file is reported and nothing offers to fix it: an adopt would overwrite a
hand-written description, so a malformed one is a question for the developer.

### A branch from a branch

`appian-dev checkout -from`. This is a command and not a tool, and it works with no server running:

```bash
appian-dev checkout -from ACME -name "Fix scoring"
appian-dev checkout -from ACME -name "Fix scoring" -description "Closed issues score 0."
```

It copies the parent's object files into a folder beside the parent's, named after the new branch,
and records `origin.kind: branch`. Nothing is sent to an environment — this is a file walk, seconds
rather than the minutes a checkout costs — and the parent is not touched in any way.

It also **registers** the new branch, so `list_branches` and the branch tools can address it by name
immediately. If it cannot (an unwritable config), it says so, names the folder, and exits non-zero —
the folder is complete either way, and `appian-dev branch adopt -C <dir>` finishes the job.

The new branch's **merge base is the parent's files as they are now**, so it opens with every object
`same` even where the parent has edits its environment has never seen. That is the point: what you
then change in it reads as your work rather than as your parent's. An unmerged **draft** the child
inherits is shared the same way: a merge between the two reads each side's edit against the draft as
it was at the copy, so a draft only one of them edited merges cleanly, and only one edited on both
sides is a conflict.

**Parallel children.** Several children of one parent can work at once and merge back one after
another; a draft edited in only one of them merges into the others without force. Two things to plan
for:

- **A name is one object.** Two children that each run `new` for the same name hold two different
  objects, and the second to merge into the parent is refused, naming the parent's draft. Agree names
  up front, or have one child create the shared object and the others take it from the parent.
- **Merge the shared objects first.** A child that changes a rule's inputs breaks its siblings'
  callers once it lands in the parent; merge it, then carry it on to the other children from the
  parent (`appian-dev merge -to branch:<child>` there) and run `check` in each before it merges back.

**If the parent holds work its environment does not have, the copy is refused until you say which
state to take**, and the refusal lists the objects because which they are is what decides the answer:

| | What the new branch starts from |
|---|---|
| `take: files` (`-take files`) | the parent's files as they are — local edits and unmerged drafts included |
| `take: mergeBase` (`-take merge-base`) | the version the parent last checked out, discarding both |

Neither is a default. Copying a half-finished edit without saying so and discarding one without
saying so are both wrong, and with nothing unmerged the two are the same bytes anyway.

The environment at the root of the chain stays recorded (`upstream`), so a child of a child still
names the site its objects came from.

### Where a child merges to

`appian-dev branch` on a child reports `merge to  branch:<parent>`, and that is where `merge_branch`
sends it: a child's default destination is its **parent**, not the site at the root of the chain. So
work flows back the way it came, one hop at a time, and the parent's own merge is what applies any of
it to an environment. A child's merge is therefore a file copy — everything under *Where a merge
goes* about a `branch:` destination is true of it, including that neither side's merge base moves.

Two consequences:

- **`origin` on a child means the parent**, so the site is only reachable by naming `env:<name>`
  outright. That is occasionally what you want and usually not; the destination is in the response
  either way, so read it.
- A child is a fine place to try something, review it locally, and then apply the change in the
  parent — the child's edits are files, so `appian-dev diff -against branch:<parent>` (or
  `branch_status` with the same `against`) is the change, taken offline.

**A child cannot be rebased.** `rebase_branch` refuses it rather than advancing the base to the
site, which would take the child past work the parent has not merged yet. The way to bring a
parent's changes down is a merge from the parent — see *Rebasing* below.

**Both records are editable, through `appian-dev branch describe`:**

```bash
appian-dev branch describe -merge-to branch:"Web work"   # send this branch's work elsewhere
appian-dev branch describe -merge-to origin              # back to where it was checked out from
appian-dev branch describe -origin env:mattcp8           # only for a branch whose origin is unknown
```

- **`-merge-to`** sets the destination `merge_branch` takes by default — `env:<name>`,
  `branch:<name>`, or `origin`. Reach for it when a child's work should go somewhere other than its
  parent; it changes the default, and naming `to` outright still overrides it.
- **`-origin`** fills in where a branch was checked out from, and is **refused on a branch that
  already has one** — it is for an adopted directory whose origin nothing recorded, not a way to
  repoint a branch. Setting it matters because `rebase` refuses a branch that merges somewhere other
  than its origin, so these two records are read together.
- **`-app-name`** is on `appian-dev branch connect`, and binds the branch to an application by
  looking the name up. `-name` and `-description` are the other two fields `describe` writes.

## The `appian-dev` Verbs

Every verb takes paths, globs, a collection directory, a bare pattern over file names, or nothing at
all for the whole branch — `tour` is the exception, and takes tour names. Every one takes `-C <dir>`
when the shell is not inside the branch and `-json` for a machine-readable report. Exit status is
**0** clean, **1** findings, **2** could not run — so any of them can gate a script. Under `-json` a run
that could not run still answers in JSON: `{"error": "…", "exitCode": 2}` on stdout, the same sentence
on stderr.

**Every invocation names a verb.** `appian-dev` with no verb prints the verb list and exits 2, and
so does a mistyped one and one that leads with a flag — nothing starts a server by accident.
`appian-dev help` prints the same list to stdout, `appian-dev serve` is the local server and the
browser UI, and `appian-dev version` prints the build, its skill contract and the build of the
server currently running — which is the one to run first, since a binary older than these notes
refuses keys documented here (see the top of SKILL.md).

### The setup flags, which are mostly not yours to pass

These are here so you recognise them in a developer's shell history or a script, and know which one
explains a surprise. Running them is the developer's job, except where noted.

- **`-config-dir <dir>`** — where the config and the session live, default `~/.appian`. Taken by
  every verb that reads a configuration at all, and it means the same in all of them: the
  environments `-on` and `-against env:` resolve against, the branch registry, and the address of
  the running server are read out of the directory it names. If a verb cannot see an environment the
  developer says is registered, a `-config-dir` somewhere in how the server was started is the first
  thing to suspect: a server started against one config directory and a verb run against another are
  two different machines as far as this tool is concerned, and passing the same `-config-dir` to the
  verb is what makes them one again.
- **`appian-dev serve -addr <host:port>`** picks the listen address (default `127.0.0.1:0`, a free
  port) and **`-no-browser`** starts it without opening one — which is the form to suggest when a
  developer is on a machine with no browser. Do not start a server on a fixed port yourself: another
  agent's may be there.
- **Stopping and restarting the server: `appian-dev stop` and `appian-dev restart`, and nothing
  else.** `stop` ends this installation's server and its branch workers, and only after checking the
  recorded process really is that server; a stale record is cleaned up without signalling anyone.
  `restart` is stop then serve. `serve` refuses while the server is already running and names it —
  read that as "it is up", not as a reason to kill something. **Never run `pkill`, `killall` or
  `kill` on an appian-dev process, or on any process you did not start yourself:** the machine may
  be shared, and a pattern like `pkill -f "appian-dev serve"` ends other people's servers along with
  yours. If `stop` refuses, report its message to the developer rather than working around it.
- **`appian-dev mcp -server-url <url>`** points the bridge at an already-running server instead of
  discovering one through the endpoint file, and **`-no-autostart`** makes it fail rather than start
  or replace a server. Both belong in an MCP client's config, which is what `init` writes.
- **`appian-dev init`** writes the agent configuration, and which agent is a flag: **`-claude`** (the
  default — `.mcp.json` and `.claude/skills`), **`-kiro`** (`.kiro/settings/mcp.json`, `.kiro/skills`
  and a steering file), **`-codex`** (the MCP servers into `~/.codex/config.toml` and a section in
  `AGENTS.md`, with **`-codex-config`** naming a different file). **`-docs-mcp`** also registers
  Appian's public documentation MCP server; **`-environment-tools`** also registers the Python MCP
  server that calls the environment plugin directly, with **`-python-branch`** naming the
  `lcp-mcp-server` checkout it runs from. **`appian-dev login -python-project <dir>`** is the same
  checkout for the login.
- `init` **checks nothing out** — a directory it has just prepared holds no application until a
  `checkout_branch` or an `appian-dev checkout`.

**`appian-dev status`** is the one to run when you do not know what state the branch is in — the
equivalent of `git status`, and the thing to reach for when a session resumes or a command says
something you did not expect. Offline, and about the LOCAL side only: how many objects there are, how
many are edited, added, deleted or in sync, and — before any of that — **whether a merge or rebase is
half-finished**, with the conflicted files and the two ways out. A clean report says what it did not
read, since a status with no findings is not "the site agrees"; that is `diff -against` and
`branch_status`.

**`appian-dev revert <path…>`** is the undo for a local edit or a pending delete: it writes back the
version this branch CHECKED OUT, from the copy the branch keeps, and reads no environment. A path is
required — there is no whole-branch form, because the work it discards is unrecoverable. It refuses a
file with conflict markers (`appian-dev merge -abort` is that one's undo), a draft, and an object with
no stored copy, each because writing over it would lose the only copy of something. `revert_object`,
the tool, is the other version: what the site holds NOW, which on a branch that has been sitting is a
different file.

**To discard a draft, delete its file** — that is the whole operation. `status` then lists it as
`discarded`, the next command that loads the branch's data drops a draft record type's local table, and
the next merge forgets its entry without a request. Do not edit `.devmcp/drafts.json` or the data file
by hand: an entry removed while another file still names the draft is a `no-such-draft` error there.

**`revert` is the undo for object FILES only — the undo for the branch's DATA is a different pair.**
Clicking through a page with `sail` writes rows, runs and pauses for real, and `revert` neither
reverses nor reports that. `appian-dev checkpoint <name>` copies the branch's data aside and
`appian-dev restore <name>` puts it back; the two are disjoint from `revert` in both directions —
neither verb touches an object file, a mock or a `scenario.yaml`, and `revert` touches no row. Unlike
`revert`, `restore` has no whole-branch form either, and for the same reason: it names the checkpoint
or it refuses. `references/local-testing.md` has the loop.

**`appian-dev users` is the branch's PEOPLE** — who a test or a rendered page can run as, and which
groups each of them is in. Every evaluation here happens as somebody: `loggedInUser()` answers one, a
component behind an `a!isUserMemberOfGroup` gate asks about one, and a record's security is written in
terms of them, so this list decides what any of it can see. Offline, and about this branch's own data
file; fetching the *site's* people is `checkout -runtime-data`, which is a different thing.

```bash
appian-dev users                                        # who this branch holds, and their groups
appian-dev users -add zz.reviewer -first Zoe -last Reviewer
appian-dev users -add zz.lead -admin -in Designers      # -admin is a user TYPE
appian-dev users -add-to Designers zz.lead basic.user   # people already here, into a group
appian-dev users -remove-from Designers basic.user
appian-dev users -remove zz.reviewer
```

- **A branch nobody has fetched a site's people into holds four STAND-IN accounts** —
  `Administrator`, `admin.user`, `designer.user`, `basic.user` — created with the branch so it can be
  tested at all. They are on no site, their addresses are at `example.com`, and the report says which
  accounts are stand-ins, because the names cannot: a real site is free to have an account called
  `admin.user`.
- **`-add-to` is how a group gate stops answering false**, and it is the whole of the job — no
  `sqlite3`, no id to read off a log line. See *Making a group gate answer true* in
  `references/local-testing.md`.
- **A group is named either way**: `Designers` as a designer reads it, or the stored
  `###GROUPS_ROLE_DESIGNERS_NAME` that `a!groupsByName` searches. The groups that can be named are
  the platform's own plus **every group this branch carries a file for, merged or not** — an unmerged
  one gets the same id here that a test run gives it, so the application's own gates are reachable on
  a branch with no site behind it. No group is *created* here: a group is a design object, so adding
  one means adding the object.
- **`-remove` takes their memberships with them**, which is not optional: a membership row naming
  somebody the directory no longer holds reads as *no membership*, not as a broken row. The last
  person cannot be removed, since a directory with nobody in it answers every `user()` lookup as "no
  such user".
- **A push does nothing with any of it**, for two separate reasons. A membership naming a stand-in
  account is reported unresolved and left exactly as it is in both directions — never added to the
  site's group and, more importantly, never removed from it. A membership in one of this branch's own
  **unmerged** groups is skipped as a whole group, because no site has a group with its uuid. Merge
  the group and the next push can carry its membership.
- `-first`, `-last` and `-admin` describe one account being added, so they are refused alongside two
  `-add` flags rather than silently applied to both.

Two more verbs are about the branch rather than about its files: `appian-dev branch` reads and edits
this branch's identity, offline, and `appian-dev checkout -from <branch>` makes a new branch out of
one you already have, also offline. Both are covered under A Branch's Identity above.

**`appian-dev checkout` also checks out from an environment**, which is the same work
`checkout_branch` does and takes the same three options under command-line names:

```bash
appian-dev checkout -app-name "Issue Tracker" -env "Dev Site"   # or -app <uuid>
appian-dev checkout -app-name "Issue Tracker" -runtime-data     # also the site's rows and groups
```

- **`-app-name`** resolves an application by name, `-app` by uuid; `-env` says which environment and
  is required unless exactly one is configured — it does not go looking, so an application on two of
  your environments is two separate checkouts.
- **`-runtime-data`** is `runtimeData`: every record type's rows, plus the group memberships this
  branch's groups hold. **`-sync-users`** is `syncUsers`: the local user table, and the memberships of the branch's groups. **`-overwrite-local`**
  is `overwriteLocal`: replace a checkout already in the folder.
- **Each of the three REPLACES rather than merges, and nothing keeps a copy.** A row or a user
  somebody made here for a test is gone. That is why none of them is a default, and why a checkout
  into a folder that already holds one refuses until you pass `-overwrite-local`.
- A data pass that fails does **not** fail the checkout — the objects landed and the exit status says
  so — and the line-by-line report is the only place those failures appear. Read it.
- **Rows are read as the environment's account, through each record type's row security.** A record
  type with a security expression or security rules is filled with only the rows that account may see —
  often none — and the report names each one (`none of its rows are visible to <account>`; in the JSON,
  `runtimeData.rows.filled[].rowSecurity` beside `rows.readAs`). That is the security working, not an
  empty table and not a failure. To work with more rows, write them in
  `data/default/rows/<record type uuid>.csv`, or check out signed in as an account the security lets see
  every row. Never loosen the security to fill the table: that change ships.

Unlike the offline forms this one needs the **running local server**, because that is what holds the
session, and that server needs the environment's password this session (`appian-dev login` provides
it). `-runtime-data` and `-sync-users` are refused on `-from`: a branch copy is a file copy and
brings its parent's rows, groups and users with it already.

**`appian-dev env`** is about the *environment* rather than the branch, and reports what a site offers
out of the inventory a checkout cached — offline unless you ask for otherwise. Its useful half is the
**data sources** — the list a new record type's `dataSourceName` has to name one of, by the name the
field carries (the create refuses a data source's uuid). Run it when `new recordType`
refuses to choose between several, or when a merge rejects a data source. `-env <name>` reports one
from anywhere; with no flag it reports the environment this branch was checked out from.

`-refresh` reads the site again before reporting, through the **running local server** because that is
what holds the session. Reach for it when the cache is stale or empty: an environment changes on its
own schedule, so a long-lived branch nobody is checking out today can be pointed at a site that has
gained a data source since. Without it, exit 2 means nothing has ever been fetched from that
environment — a cache to fill, not a fault.

**What a node type or a function takes is in the branch, as text**, from the site the branch runs on:
`.devmcp/node-types.txt` (every node type's inputs and outputs — name, type, list or not, required or
not) and `.devmcp/functions.txt` (every function's parameters with their types and help text, and
every `a!` system rule's parameter names). Each node type and function also says whether THIS
appian-dev's local runtime runs it — the site runs them all — so a model or rule leaning on one that
is "not run locally" is known before it is run, and is answered by a mock or tested on the site.
One line per input or parameter, each led by its owner, so `grep sendemail3 .devmcp/node-types.txt` is
a node type's whole signature; for a function, `appian-dev functions a!queryFilter` prints it on one line
(`-v` for each parameter, `-search <word>` to find one). Every `check` rewrites them from the cached inventory. `appian-dev env -describe
<type or function>` prints the same for one name.

The same verb registers and edits an environment: `appian-dev env <name> -add -host <hostname>
-username <account>`, and `appian-dev env <name> -host <hostname>` to move one. **`-host` is the bare
hostname** — `mysite.appian-sites.net`, no scheme and no path. A URL is accepted and reduced to that,
and the command prints the reading it took (`Reading -host "https://…/" as …`), so if you were handed
a URL, pass it as it is and check that line rather than trimming it yourself. The same verb carries the two guardrails, and the asymmetry between them is the point:

- **`-read-only` forbids every write to that environment from this machine**, and works from here.
  Tightening is always allowed, so this is the flag to reach for when a site turns out to be one
  nobody should be writing — you do not need a person to protect something.
- **`-writable` lifts that veto, and `-set-merges agent` grants the merge tools a writable
  environment** (`-set-merges human` restricts it to a person clicking Merge in the web interface).
  Both are **refused from the command line** whatever the flags say: a command line cannot say whose
  shell it is running in, so it is not granted the exemption a click is. `-set-merges human` and
  `-read-only` are real flags here because they only ever tighten.

So a refusal from these is the design and not a defect, and the answer is never a different flag —
it is asking the developer to make the change in the web interface. Note too that this is the
human-in-the-loop guarantee rather than a security boundary; the airtight version is a read-only
plugin at the server.

**`merges: human` is why a tool can be missing rather than refusing.** On an installation where no
environment allows agent merges, the MCP bridge withholds `push_data` from `tools/list` outright, so
it is absent rather than present-and-refusing. `merge_branch` stays listed — its other destination
is another local branch, which writes files and contacts no site — and carries a note in its
description saying what this installation's policy is. A tool you expected and cannot see is this,
not an old binary.

**Three verbs are not a function of the files at all**, and they are the ones that reach past the
branch folder:

- **`appian-dev login "<environment>"`** opens a browser so the human can authenticate an environment
  that has no credential yet, and caches the session for the server to pick up. This one needs a
  person at the keyboard — see the last of the Error Patterns below for when to reach for it.
- **`appian-dev rebase`** advances the branch's merge base to what its origin holds now, and reads
  the origin to do it. It contacts the environment through the **running local server** rather than
  directly, because that is where the session is; with nothing running it refuses and says so. See
  *Rebasing* below.
- **`appian-dev support add`** and **`appian-dev support refresh`** read another application out of an
  environment, through the running server for the same reason. Only those two halves of the verb do:
  `appian-dev support` and `support remove` are this branch's own directory and need nothing. See
  *`support`* below.

Everything else here is decided from the files alone: no server, no session, no password, no network.

```bash
appian-dev check                                    # the whole branch
appian-dev check interfaces/ACME_form.yaml          # one file
appian-dev check 'ACME_SC_*.yaml'                   # a pattern over file names
appian-dev check expression-rules                   # a collection
appian-dev check -list                              # the checks it runs, without reading a branch
```

### `check` — does it hold together

Six layers, all decided locally. No server is contacted and nothing is evaluated. The layer is the
first word of a finding's bracket, and `check -list` prints every check under it as the question it
decides — which is the only way to tell a clean run from an unimplemented one.

| Layer | Question | Decided from |
|---|---|---|
| `parse` | Is this valid YAML? | the file |
| `shape` | Right fields, right types, required fields present? | the API schema |
| `structure` | Does a process model's flow hold together? | Appian's own modeler validation, ported |
| `reference` | Does what it points at exist? | the branch's files and its checked out graph |
| `expression` | Does every rule, constant and **function name** an expression uses exist? | a static walk of the parse tree, plus the cached function palette |
| `scenario` | Do the hand-written files a test run reads line up with the branch? | `data/` and the objects its worlds name |

A finding names which check inside its layer produced it, after a colon: `reference:rule`,
`reference:constant`, `expression:function`, `expression:syntax`, `structure:exit-flow`. Grep on
that when you want one class of problem. A few are bracketed with no layer at all, because what they
decide is not a question about their layer's method — `arity` and `function` are printed whole, and
two of the `expression` layer's checks are bracketed `reference:rule` and `reference:constant`. So
the name to grep for is the one `-list` prints, not the layer name plus a guess.

One expression check is about a field's **type** rather than a name's existence:
`expression:recordFieldExtraLongText` is a record grid or card choice layout querying an **extra long
text** field, which the server refuses outright — such a field can only be read by
`a!queryRecordType()` or `a!queryRecordByIdentifier()`. It is decided from the branch's own
`record-types/*.yaml`, so a component over a record type nobody checked out is reported as not
checked rather than as clean.

**A grid queries more than its columns name.** Its query is every field of its record type that the
platform's record-field discovery finds in the **whole interface** — a field reaching a column through
a local, one read inside a rule a column calls, and, when that discovery fails (a platform defect),
every field the interface or its rules mention at all. `check` runs the same discovery, so it can
flag a grid whose columns never mention the field; the finding then says why the field is in the
query, where it is referenced, and how to keep it out. For a grid that should show the long field per
row, the fix that passes is: list the fields the grid needs in `a!recordData(…, fields: {…})`, leaving
the long field out, and read it in an expression rule the column calls with the row's id
(`rule!X(id: fv!identifier)`, which runs `a!queryRecordByIdentifier(…, fields: …)`). A
`a!queryRecordByIdentifier()` written inline in the column is still part of the grid's query and is
refused again.
This is the one check that enters the rules an expression calls.

A grid **behind a condition** — a `showWhen`, an `if` or `a!match` branch — is an error too, though the
server **saves** it: its save-time validation does not take the branch, so the merge goes through and the
page fails every time that branch renders. The message says the save succeeds, so a merge that went
through is not mistaken for a grid that works. A grid fed **rows** (a query's `.data`, a
`forEach`, a list) queries nothing and is not reported; one whose `data` arrives as a rule input is
the case `check` still cannot decide, and says so.

**Expressions are resolved, not evaluated.** Every reference in the whole parse tree is looked up,
including the ones inside a branch no evaluation would have taken; no callee's body is entered, the
extra-long-text check's discovery above being the one exception. So a
broken rule is reported against the rule that is broken, not against the fifty rules that call it.
That is why the command is authoritative rather than a cheap approximation. It also means `check`
says nothing about *types*: a rule called with a Text where it wanted a Date resolves cleanly, and
the server is what rejects it.

**Function names are answered against the site, not a built-in list.** A checkout fetches the
environment's function palette, and from then on a name that palette does not offer is an error, and one
its evaluator holds but its expression editor withholds is a warning — deprecated, or a platform
internal. The palette is a cache, so this stays offline and the report says how old the answer is;
a checkout refreshes it. Not a reason to run one mid-task: a checkout over local edits it would
replace is refused, and a stale palette costs a warning where the newest answer would have been
silence. With no palette, an unrecognised name is reported as **not checked**
rather than as an error — a plugin function is real, installed, and in no list this command ships
with. What is an error either way is a name **within two edits of a documented function**, which is
a misspelling rather than an absence.

Each finding carries a severity: **`error`** (a merge would fail or would not do what the file says),
**`warning`** (legal but probably a mistake), **not checked** (the answer is not this branch's to
give — usually a uuid or rule belonging to an application nobody checked out, or a reference the
object already carried before you touched it). A not-checked finding is neither a pass nor a
failure: it is counted in the summary and listed with `-all`.

A name this branch cannot account for is **only an error when the branch's own copy of the object
did not already have it.** A reference that came down with the checkout may well point into an
application nobody checked out — and `support` below is how that application is brought in so the
name resolves.

Findings print **one per line, grouped under the file's path**, with the line number, the severity
and which check decided it:

```
expression-rules/ZZ_Demo.yaml
  4: [error reference:rule]  rule!ZZ_NotThere is not in this branch — check the spelling; it may also live in another application
```

The path is the heading, not part of the line, so grep for a finding and read the heading above it —
or use `-json`, where every finding carries its own path.

A merge runs these same layers itself and refuses on an error, so none of them can slip through.
Running the command is how you learn it before the merge instead of from a rejected write.

For the full generate → check → fix loop and what to do with each error class, load
`validation-checkpoint.md`.

### `lint` — what the designer would have said

Appian's own design guidance over the same expressions, reimplemented locally: unused local
variables and rule inputs, missing domain prefixes, keyword syntax, undocumented functions,
improperly scoped variables. **Nothing runs it for you.** One part of it is not advice: the site
refuses to save an expression rule or interface whose expression adds any of it, so `check` reports
that part as an error (`refused-guidance`) and a green `check` means the merge will take the file.

A few checks are this toolchain's own rather than Appian's — a `.totalCount` read off a query that
did not ask for one, and an extra long text field queried by a component behind a condition. Both
are defects no server reports, in one direction or the other: the first answers `-1` at runtime, and
the second is the error `check` refuses, hidden where the designer's validation cannot reach it.
`lint -list` names whose each check is.

```bash
appian-dev lint
appian-dev lint -new interfaces/ACME_form.yaml   # only what is not already in the checked out copy
appian-dev lint -all interfaces/ACME_form.yaml   # every finding, not five per check
appian-dev lint -list                            # the checks this build runs, without reading a branch
```

`-list` is spelled the same on all three of `check`, `lint` and `fmt`, and the three catalogues are
disjoint: a key in one is in neither of the others, so "absent from `lint -list`" is not "not
checked anywhere".

`lint` does **not** check that a file is well-formed or that its expression compiles — that is
`check`. An expression this runtime cannot parse is reported as not checked rather than as an error,
because it may be a gap here rather than in the expression.

Guidance is advice: only the platform's HIGH-severity checks are errors, because a real application
carries correct warnings and a warning does not fail the command. **`-new` is the one to use
while editing an existing object** — it lists only what your change introduced.

One check depends on the environment. Which keywords a call may use are the callee's own parameter
names, and a plugin function's live only on the site it is installed on — so a keyword written on
one is reported as not checked until a checkout caches that environment's palette.

### `test` — the object's own stored cases, and the kinds that store none

Runs the test cases stored on a branch's expression rules and interfaces: the designer's own
inputs, the designer's own expected output. **This is the only verb that evaluates.**

**Five kinds are run, in two ways.** An expression rule and an interface store cases, so running
them runs the cases. A process model, a record type and a site store none and the local runtime
evaluates all three, so **naming one evaluates it**. No other kind is run at all: naming a folder or
a constant is one line and exit 2 rather than a test that did not run.

A run over the **whole branch** — no paths, or `.` — runs only the stored cases, because evaluating
every model in a branch would start every process in it.

```bash
appian-dev test                                      # every stored case in the branch
appian-dev test expression-rules/ACME_validateZip.yaml
appian-dev test -on mattcp8 interfaces                # on that environment, by name
appian-dev test -on both interfaces
appian-dev test -case negative expression-rules/ACME_validateZip.yaml
appian-dev test -on mattcp8 -input zip=02142 expression-rules/ACME_validateZip.yaml
appian-dev test process-models/ACME_CreateIssue.yaml                  # RUNS the model, LOCALLY
appian-dev test -input title='Server down' process-models/ACME_CreateIssue.yaml
appian-dev test -input-file inputs.yaml process-models/ACME_CreateIssue.yaml
appian-dev test -persist process-models/ACME_CreateIssue.yaml         # and KEEP the rows it writes
appian-dev test record-types/ACME_Issue.yaml                          # its GATES, LOCAL only
appian-dev test -row 4 -user j.smith record-types/ACME_Issue.yaml
appian-dev test sites/ACME_Portal.yaml                                # every page, LOCAL only
appian-dev test -adhoc expression-rules/ACME_validateZip.yaml         # run it, don't run its cases
appian-dev test -now 2026-01-31 expression-rules/ACME_dueDate.yaml    # pin the clock every case sees
appian-dev test -on merge-base                        # the same cases, over what you checked out
appian-dev test -on branch:web                        # the same cases, over another branch's files
appian-dev test -coverage expression-rules/ACME_validateZip.yaml   # and record what the cases reach
appian-dev test -scenario emptyDatabase                # in that world: its rows AND its mocks
appian-dev test -trace expression-rules/ACME_dueDate.yaml  # and show each case's dataflow
appian-dev test -h mocks                               # how to answer a call this runtime cannot make
```

`test -h` is a short page plus nine topics asked for by name — `inputs`, `runtimes`,
`process-models`, `record-types`, `sites`, `verdicts`, `mocks`, `trace`, `coverage`. Where this
reference and a topic page disagree, the binary is the one that was rebuilt.

- **Default is local**, which evaluates the files on disk. It costs no merge, so a failing case can
  be fixed and re-run without touching the server.
- **`-on <environment name>`** runs the *environment's own* copy, through the running appian-dev server
  which holds the session — start it first. Reach for this when the local runtime reports a
  case as *not run*: it does not implement every function, and the environment does. It also reaches
  an object whose cases were never checked out. The name is whatever this installation calls the site
  — the name you gave it when you added it — and naming it is the form to prefer, because the report
  then says which server answered: `Ran on the environment "mattcp8".` A name `-on` does not
  recognise is refused and the refusal lists the ones this installation knows, which is also what a
  mistyped `local` gets: nothing silently goes looking for a server.
- **`-on remote`** is the same run against the environment the branch is connected to, for when you
  do not want to name one. `-environment <name>` still works and is what `-on both` needs; naming two
  different environments in one command is refused rather than resolved by precedence.
- **`-on merge-base`** is the local runtime over a different *state of the same branch*: its objects
  as the last checkout or merge left them, without anything you have edited since. No server, and no
  `git stash` — what it answers is **which failures are yours**. A case that fails here as well was
  already failing; one that passes here and fails on the branch is an edit's doing. It runs in a
  throwaway copy, so `-persist` is refused (the rows would go with the copy) and so is
  `-environment`. An object created in this branch and never merged has no checked-out state, so it
  is a *not run* naming `-on local`; so is one whose stored copy is missing, which is every object on
  a branch checked out before the merge base was kept. A branch with no stored merge base at all is
  refused, exit 2, naming the checkout that would store one.
- **`-on branch:<name>`** is that same local runtime over **another branch's** files — its objects as
  they stand there, drafts included, copied to a throwaway directory and run in the copy. Two
  questions it answers: whether the branch you are merging *into* already fails this, and what
  another agent's work in progress answers without your touching a file of theirs. The name is the
  registered one, spelled as `appian-dev branch list` spells it, and the `branch:` is required: a bare
  `-on <name>` is an environment, and a branch is commonly named after the site it connects to
  (`env:<name>` is that same environment written explicitly, for a name that collides with one of the
  words). Objects are paired **by path**, so the report reads line against line with that branch's own
  run — which makes two paths a *not run* rather than a verdict: one that branch does not hold (an
  object renamed there, or one this branch created and never merged) and one holding a *different*
  object, which is what two branches each adding a rule of the same name looks like. Pairing those up
  by object is `appian-dev diff -against branch:<name>`'s job, not this command's. `-persist` and
  `-environment` are refused as they are for `-on merge-base`, the other branch's directory is left
  byte for byte as it was, and naming *this* branch is refused: its files are what a run reads
  already.
- **`-on both`** runs each case twice and reports it once at the worse verdict, counting
  disagreements separately as divergences. A divergence is worth reading — it is a real difference
  between what your files say and what the server does. A case only one runtime could run is *not* a
  divergence.
- **`-input name=value`** binds a value for one ad-hoc evaluation, repeatable, with a typed null for
  whatever is left unset. **`-adhoc`** does the same with no values, and it is what runs an
  expression rule or an interface *instead of* its stored cases — a process model, a record type and
  a site need no flag, since naming one already evaluates it. Both require you to name the objects:
  over a whole branch, `-adhoc` would start a process for every model in it. `-row` and
  `-input-file` imply `-adhoc` as well. (`-eval` is the former name of `-adhoc`, still accepted.)
- **`-input-file <path>`** is the same bindings read from a YAML mapping of `name: value`, and it is
  the better form for a value carrying quotes or newlines — a `|-` block scalar carries them
  untouched, where on a command line every inner `'` has to be escaped. A value is the text you
  wrote (`02142` stays `02142`); a list input takes a YAML list (`grades: [9, 10]`), item by item.
  It implies `-adhoc`, and a name given both in the file and with
  `-input` is refused rather than one of them silently winning.
- **An expression rule and an interface run locally**, and that is the default, like everything else
  here. `-input` names the object's **rule inputs** and each value is read against that input's
  declared type; a value of a type no literal spells takes the `=` expression form
  (`-input 'd==date(2026, 1, 31)'`). Nothing is compared — the verdict is the evaluation, and the
  line says what it answered. The object this reaches and a stored case cannot is an **unmerged
  draft**: the server has no copy of one, so the remote is the one runtime that definitionally
  cannot see it. An input the object does not declare is refused rather than dropped. `-on remote`
  runs the same evaluation on the server and `-on both` compares them.
- **A process model runs locally**, and that is the default: no server, no session, no password.
  Its STORED CASES are `data/process-params/<model file>.yaml` (`process-models.md` → *Stored
  cases*), and naming a model that has them runs them; naming one that has none runs it once.
  `-input` names its **process variables**, and the start form is not involved — you are handing the
  model the parameters a start form would have collected. A **record-typed** parameter — what a start
  form usually collects — needs the expression form, a value beginning with `=`, since no literal
  spells a record; left unset it is a null row that a Write Records node refuses. The verdict is the
  run's own outcome:
  reaching an End node **passes**; running out of flow with no End node reached **fails**, which is
  usually a gap in a decision; a model that stops for a person is **not run**, because nothing was
  asserted; and a node this runtime cannot execute is **not run** too, never a failure — that is
  coverage, not a defect in your model. Rows a Write Records node writes are visible to the rest of
  that run and stay **in memory**: the branch's `data/default/data.sqlite` is left as it was, so running
  the same model twice is the same run twice, and the run says how many rows it wrote and that they
  were not kept. **`-persist`** merges them into the file instead, which is what leaves the record
  there for the next command and for the site preview. (`-transient` is the default's own name and is
  still accepted; passing it together with `-persist` is refused.)
- **A record type runs locally too, and only locally**, and what naming one evaluates is its **gates**:
  whether this user may see the row at all, which of its views are visible, which of its related
  actions are, and what context values each of those actions would hand the process it starts.
  Nothing is written and no process is started. `-row` names the row every gate is read over, by its
  identifier; the default is the record type's first row and the run says which one it took. `-user`
  is what decides most of the answers, since a gate is usually a group membership. `-input` is
  refused here, and `-on remote`/`-on both` are refused before anything is sent: the plugin's test
  route evaluates an expression *you* supply, and a record type's gates are its own.
  - **A hidden view is a pass**, which is the one thing to know before reading the output. None of
    these gates is an assertion and none can fail — hidden from this user is the commonest correct
    answer a record type has — so the verdict says whether the gate was **answered**, and the answer
    is the word after it, `visible` or `hidden`, with the expression that decided it. A gate this
    runtime cannot read is not run; one that raised is an error. With `-json` the answer is a `gate`
    object on the case (`kind`, `visible`, `expression`, `values`), so nothing has to parse the
    sentence.
  - **A row the row-level security excludes stops the report**: it is reported once and the views and
    actions are not evaluated, because every gate reads the row and they would all report the same
    absence. An absent row reads the same way, worded apart — one sends you to the branch's data,
    the other to the record type's security rules. Naming another row with `-row` is the way past
    either.
- **A site runs locally, and only locally.** Naming one reads every page twice over: the page's
  visibility, and then the interface or start form the page actually shows, rendered as `-user` would
  get it — a person clicking each tab in turn, without a browser. A hidden page is a **pass** for the
  same reason a hidden view is, and a hidden page's interface is deliberately *not* evaluated, since
  an interface run as a user the page excludes is not a reading of that page. **INTERFACE** and
  **ACTION** pages are the two this runtime renders (an action page's target is the start form, and
  nothing is started by reading it); a record list, a report or a Process HQ dashboard is reported
  with its type named and its target not graded, because what those show is built by the platform.
  A site needs no uuid in its file to be read this way, so a page written by hand runs before the
  branch is ever merged.
- **Every other kind is remote-only** for an ad-hoc run — a web API, an integration, a constant. `-input`
  or `-adhoc` on one switches to the remote by itself, and `-on local` over one is refused rather than
  quietly turned into a live server. Naming an integration or a constant *without* `-adhoc` is refused
  too: it stores no case, and this verb has nothing else to do with it. A web API named that way runs its
  request file locally (`local-testing.md` → *Testing a web API*). And `-on remote` over a process model **starts a real process**
  on the server, which writes data. `-on both` runs it twice and reports the
  divergence, which is how to find out whether the local answer is the server's. The server waits
  30 seconds for it; **`-timeout <seconds>`**, up to 60, waits longer. A process still running when
  the wait ends is reported with its id, its variables so far and the nodes it ran, oldest first,
  with the one it is in marked `(not finished)` — a node named twice is a loop going round. It is
  still running: it can go on to write rows and send email, so look at what it did before running it
  again.
- **`-print`** adds the **value** each case produced and the value it was compared against (`-json`, not
  `-print`, shows a remote process run's variables). Without
  it a passing case prints a verdict and nothing else, so the only way to see what an object answered
  was to write a deliberately wrong expectation and read the value out of the failure message. It
  implies `-all`, changes no verdict and no exit code, and applies to an expression rule and an
  interface — a record type and a site answer *gates*, a process model answers a *run*. What comes
  back is a rendering for reading: the local runtime quotes a Text (`"02142"`) and the remote sends
  the platform's own `toString`, so the same value can arrive spelled two ways under `-on both` and
  nothing compares them. A long value is cut and says how long the whole one was.
- **`-scenario <world>`** names the **world** every case is evaluated in: a directory under the
  branch's `data/` holding that world's rows *and* its hand-written answers to the calls this runtime
  cannot make — a function it has not implemented, an integration's endpoint, a smart service a node
  runs. One flag for all of it, so a case cannot query one world's rows and be answered by another
  world's mock. Without it the world named `default` is taken, and a name the branch does not hold
  **stops the run** and lists the ones it holds rather than falling back: a run that asked for
  `emptyDatabase` and silently got another world would report that world's behaviour as the
  application's. Which world a verdict came from is printed before any case runs. **Local only** —
  `-on <environment>` reaches a real Appian, which makes these calls itself, so a `-scenario` beside it
  is refused rather than dropped. `local-testing.md` → *The world a run is answered in* is the file
  formats; `appian-dev test -h mocks` is the full account.
- **`-trace`** reports the **dataflow** of each case on stderr beside its verdict: every call with the
  arguments as the evaluation actually produced them and what it returned, every local variable with its
  value, and the failure chain ending on the node that raised — including the gate a related action is
  tested through. Local runs only, and it **requires you to name the objects**: a reading is hundreds of
  records for a real interface, and one per case over a whole branch would bury the case you are asking
  about. **`-trace-calls`** shows the calls and the local variables only, dropping intermediate values
  and variable reads, and turns `-trace` on by itself. **`-trace-limit`** caps the records kept per case
  (50000; `0` for no limit) — what is past it is **counted in the line above the block** rather than
  dropped silently.
- **`-now`, `-timezone` and `-locale`** pin the environment every case evaluates under, which by
  default is the real clock, `GMT` and `en_US`. `-now` is how a case about a date can be run — or
  **written** — without the answer moving: `date(45, 1, 1)` is 2045 today and 1945 in 2046, and a rule
  comparing a stored date to `today()` passes only for as long as the fixture is in the future. It
  takes `yyyy-MM-dd HH:mm:ss` or `yyyy-MM-dd`, read as a wall clock **in the run's own zone** — so
  `-now '2026-01-31 09:00:00' -timezone America/New_York` is 09:00 in New York, and 09:00 GMT without
  the zone. `-timezone` is an IANA id and `-locale` one of the 26 supported **language** tags (`de`,
  `ja`, `pt`) — `de_DE` is refused, because a country tag is a locale of its own on a real site and
  which tags are enabled is that site's configuration. All three reach everything a run evaluates —
  a stored case, a rendered page and its visibility guard, a process model's nodes — so one run
  cannot disagree with itself about what day it is, and when any of them is given the report closes
  with the instant, the zone and the locale it used (`-json`: `evaluatedIn`). The REPORT follows the
  zone too, which matters for the two types that carry one: a `Date with Timezone` or a
  `Date and Time with Timezone` printed by `-print` reads back in the run's own zone, so the same
  instant under `-timezone Asia/Tokyo` and under the default prints as two different wall clocks and
  neither is wrong. They are **refused with
  `-on remote` and `-on both`**: a server evaluates on its own clock, and pinning one side only would
  report a divergence for every date-sensitive case in the branch. `-on merge-base` takes them, being
  the same evaluator — and a date-sensitive case has to be pinnable in both states to be comparable.
- Values are literals, not expressions: `zip=02142`, not `zip="02142"`. Dates `yyyy-MM-dd`,
  datetimes `yyyy-MM-dd HH:mm:ss`, times `HH:mm:ss`.
- **`-user` sets the account each case evaluates as**, which is what `loggedInUser()` answers, and a
  local run **must have one**: nothing evaluates anonymously on a real server, so a run with no account
  is refused up front (exit 2) rather than left to fail if a case happens to ask who is logged in.
  Without the flag it is the username every configured environment agrees on, and the refusal names
  which of the three absences it found — nothing registered, an environment with a host and no
  username, or two naming different people. `-on remote` needs none of this: the server takes the
  identity from the session the request authenticates with.
- **`-coverage`** records what the run reached, one file per object whose cases ran and one per process
  model that ran, to `.devmcp/coverage/<path>.coverprofile`. It changes no verdict and no exit code —
  a run that could not file a measurement still reports what it found. **`appian-dev coverage` is the
  verb that reads these**, and the ordinary loop is `test -coverage` over what you are working on and
  then `coverage` to see where the branch stands. Four kinds record nothing and each says so with its
  path and the reason: a record type and a process model's *own* expressions are inline texts nothing
  outside the object can name, so the runtime cannot key them; an `-adhoc` run's expression belongs to
  no stored object; and a site's pages are what `appian-dev itest -coverage` measures. What a model's
  run *does* record is its nodes and edges, plus the rules and interfaces it called. A reading recorded
  under `-case` holds one case's coverage in the file a report reads as the object's, so the selector
  goes into the file's note — the numbers alone cannot tell it from an object whose other cases do not
  run.

- **The account of the branch** on standard error — its rows, its groups, a function it had to
  answer from a mock, a record type that did not register — keeps only its **warnings** over a run
  where every case passed, and leaves out its counts of rows, people and documents. Those warnings are
  about the branch, not the run, so once they have been shown a clean run says in one line that they
  are unchanged, until they change. **`-verbose`**
  prints all of it; **`-quiet`** (**`-q`**) none of it. Over a run with a failure, an error or a case
  that did not run, all of it prints, which is where it diagnoses: a not-run is most often the row
  that is not there or the function nobody mocked. What the run reports *as it evaluates* — an
  integration it approximated, what each object's coverage recorded — is never withheld.

Four verdicts. Three come from Appian — **pass**, **fail**, and **error** for a case that never got
as far as asserting anything. The fourth is local: **not run**, and it is not a pass. An object with
no stored cases is not run; two thirds of the objects in a real application have none, and calling
those green would report a branch as tested when most of it is not. A case the *local* runtime
cannot evaluate is also not run, never failed — an unimplemented function is a gap here, not a
defect in the application, and `-on remote` is how to get an answer anyway.

A not-run does not fail the command. Failures and errors are listed; over a whole branch, passes
and not-runs are counted and listed with `-all`.

**What a case read.** Under a listed case whose evaluation read data (a local run), up to three
indented `queries:` lines say how many queries it ran and which cost something on the platform:

```
interfaces/ACME_Questions.yaml: pass ad hoc: …
  queries: read 12 record queries: 10 once per item of the a!forEach at interfaces/ACME_Questions.yaml:8 (10 items, through rule!ACME_QuestionText), 2 others; the platform pays a per-item read per item too
  queries: the a!forEach at interfaces/ACME_Questions.yaml:21 ran once, so its per-item cost is unmeasured — a run over more items is what shows it
```

A per-item read is named only where the site pays it per item too; a repeated identical
`a!queryRecordType`, `a!queryEntity` or `a!queryRecordByIdentifier` is not, because the platform
caches those within one evaluation. A loop that ran once (or over nothing) says nothing about a page
of fifty — give the case more rows or items to measure it. Fix a per-item read by querying once
outside the loop and indexing the result. `-json` carries the same as `queries` on the case:
`reads`, `byKind`, `perItem`, `unmeasuredLoops` and the printed `lines`. Nothing is printed when the
case read nothing.

### `eval` — one expression, with no object to put it in

Evaluates expression text in this branch's world and prints what it answered, with its **type**.
This is the verb for a question about the *language* — what `sum({null, null})` returns, whether
`today()` moves with the session's zone — asked while writing a case rather than about an object.

```bash
appian-dev eval 'sum({null, null})'
appian-dev eval 'rule!ACME_total(cons!ACME_RATE)'
appian-dev eval -timezone America/New_York 'today()' 'now()'
```

The branch is the point: `rule!`, `cons!` and record references resolve against the objects in it, a
query reads its rows, and `loggedInUser()` answers the account `-user` names. It is the same
evaluation `test -adhoc` gives an object, over text you typed instead of an object's body — so a
hypothesis does not have to be parked inside an unrelated rule to get answered, which is what
callers were doing before this verb existed.

**Quote the expression in single quotes, and put the flags before it.** A shell otherwise expands
`!` and `$` and swallows the parentheses. This verb deliberately does not reorder its arguments —
that is what keeps `-1 + 2` from being read as a flag — so a flag written *after* an expression is
not parsed at all, and is refused as the misplaced flag it is rather than evaluated as more
expression. Text that really does begin with a minus sign goes after `--`:
`appian-dev eval -- '-1 + 2'`.

Three exit codes, and the third is the one worth branching on: **0** every expression answered,
**1** one of them was wrong — a syntax error, an unknown function, a type mismatch — and **2** this
runtime could not evaluate one. A gap is not an answer, so
`appian-dev eval 'a!someFunction()' && echo works` does not print `works` because the function is
unimplemented locally.

What the run read of the branch — its rows, its groups, a record type that did not register — goes
to **standard error, after the answer**, because it says what a query in the expression was able to
answer with: an empty result is a different fact when the record type holds no rows. Over a run
where every expression answered, only its warnings print, and only until they have been shown once — after that a line says they are unchanged; **`-verbose`** prints its counts too, and
**`-quiet`** (**`-q`**) nothing. Over one that was wrong or not evaluated, all of it prints, which is
where it diagnoses.

An answer that read data has the same `queries:` lines under it that `test` prints under a case —
`queries: read 3 record queries: 3 once per item of the a!forEach at line 1, column 1 (3 items,
through rule!ACME_itemById); …` — and `-json` the same `queries` field on the reading.

**On the site: `-on remote`** (or `-on <environment name>`) sends the expression to the environment
through the running appian-dev server and prints the site's answer — **use this instead of shipping
or merging a debug or probe rule**; it stores nothing on the site.

```bash
appian-dev eval -on remote 'rule!ACME_total(cons!ACME_RATE)'
# Number (Decimal): 3.0
# Evaluated on the environment "dev" as builder.user: its queries read what that account may see, and rule!, cons! and record references are the site's merged objects, not this branch's files.
```

It evaluates **as the environment's account**, so that account's permissions decide what its queries
see — not a persona's; for that, evaluate locally with `-user`. `test -on remote` runs as that account
too. **What that account cannot see makes an answer false or empty, never an error**: a gate on a group
hidden from it answers false whoever it asks about, `a!groupsByName` answers `{}`, and a query returns only
the rows its row security lets that account read. A group check that is false for every person you try is
the sign. To confirm it, evaluate locally as the same account (`appian-dev eval -verbose -user <account>
…`, on a branch whose people came from the site): a `<account> cannot SEE N of this branch's groups (…)`
line names the groups. Then ask the developer for an account that can see them, rather than changing
the groups' visibility or security to make a probe answer. `rule!` and `cons!` are the site's
merged copies: an expression naming an object with unmerged edits here, or an unmerged draft, is
refused (evaluate locally, or merge first). `-user`, `-now`, `-scenario` and `-live` are refused with
it; `-locale` and `-timezone` are sent. A site whose plugin does not serve free-text evaluation (it is
registered only where Appian engineering features are on) is refused in those words — then put the
expression in a merged rule and run `appian-dev test -on remote -adhoc` on it. A read-only environment
is refused, as `test -on remote` is. `-json` adds `where`, `environment` and `account`.

`-user`, `-now`, `-timezone`, `-locale`, `-scenario` and `-json` mean what they mean on `test`.
`-user` is required unless the environments registered on this machine agree on one username.

### `fmt` — canonical form

Rewrites object files the way a checkout writes them: the same encoder, the same key order, the same
block scalars for multi-line expressions. **There is nothing to configure** — the canonical form is
not a style, it is what a fresh checkout would have produced, so a formatted file compares clean
against the copy the checkout stored and an edit's diff is the edit rather than the rewrapping
around it.

```bash
appian-dev fmt interfaces/ACME_form.yaml
appian-dev fmt -l          # write nothing; list what is not formatted; exit 1 if any
```

`fmt` changes how a file is written and never what it says: every rewrite is read back and compared
field by field before it replaces anything, and one that would not match is refused. A file that
does not parse is refused and named — run `check` for what is wrong with it. A file carrying a
caveat header is formatted normally, and a file of a kind that has one and lacks it **gets the
header written** — see The caveat header in [branch-basics.md](branch-basics.md).

### `itest` — a recorded sail session

Replays a branch's golden transcripts: the `sail` commands you would type against its site pages,
and the answers they gave. This is what makes a walk you did once into a regression test.

```bash
appian-dev itest                                  # every transcript
appian-dev itest itests/issue-dashboard.itest
appian-dev itest -update                          # re-record
appian-dev itest -coverage                        # replay, and record what each one reached
```

A transcript lives in `itests/*.itest` and is a file of commands and their answers — `$ sail load
<site> <page>` followed by what that answered. **There is no assertion language: the expectation is
the recording**, and `-update` re-records it, keeping comments and the account the file declares.

The pages are rendered **by the `itest` process itself**, on a port it picks on the loopback, with
sail pointed at that. So there is no server to start, no branch to register, no environment and no
password — which is why a transcript can run on every edit rather than once before a demo.

What is recorded is a projection of sail's `--json`, not the prose it prints for a reader: that text
is deliberately tuned and a golden file over it would fail on every improvement to it. Component ids
and the UI tree are dropped too, because ids are positional and inserting one component renumbers
every one after it.

Five verdicts:

| Verdict | Meaning |
|---|---|
| **ok** | The command answered its recording. |
| **differs** | It answered something else, with a unified diff. |
| **broke** | The command failed rather than answering — no such page, no such component, the renderer refusing. Reported with sail's own message and never diffed, because a page that could not be driven has no answer to compare. |
| **NOT RECORDED** | A command with no recorded answer. This is a **failure**: a command asserting nothing that has run green for a week is worse than one that never ran. |
| parse failure | The transcript does not parse. |

**Steps after the one that stopped a transcript are not run** — a transcript is a session, so once a
page is not what it was, the rest would compare against a page that never existed.

`-coverage` records, beside the verdicts, every span of every expression rule and interface the
pages a transcript drove evaluated, to `.devmcp/coverage/<transcript>.coverprofile` — one file per
transcript, so a reading belongs to that transcript alone. `appian-dev coverage` reports these and the
branch visualization shows one on the transcript's card. The file carries **no total
and no percentage**: a denominator comes from the branch's own text, so whoever reads it computes one
against the checkout in front of them, and an object whose expression changed since the run reads as
stale rather than as uncovered. A process model is not measured. `itest` also takes `-on` and
`-against` to replay over another state of the application, and `-persist` to keep the rows a
transcript writes, the way `test` does; a reading is joined against **this** branch's text, so
`-coverage` with any of the three is refused rather than half-honoured.

Exit 0 when every command answered its recording; 1 for a difference, a break, a command with
nothing recorded, or a transcript that does not parse; 2 if `itest` could not run at all, including
sail not being installed. `-user` overrides the account every page renders as.

Recording a useful transcript, and what to put in one: `local-testing.md`.

### `coverage` — what the recorded runs reach

Reports what this branch's recorded test runs cover: which of its rules, interfaces and decisions they
reach, how much of each one's expression, and how much of each process model. **It runs nothing.** Every
number in it comes from a file `test -coverage` or `itest -coverage` wrote, which is what makes it safe
to run over a whole branch at any time — no process starts, no page renders, nothing is evaluated.

```bash
appian-dev coverage                              # everything recorded, both producers
appian-dev coverage -from itests                 # only what the transcripts drove
appian-dev coverage itests/smoke.itest           # one transcript's reading
appian-dev coverage interfaces/ACME_form.yaml    # what covers one object, from every reading
appian-dev coverage interfaces                   # every object under a directory
appian-dev coverage -gaps -json                  # with each uncovered region, for an agent
```

**A reading has to exist first**, and the report's second half is what to read on a branch where none
does: every runnable thing with no recording is listed with the command that records it, so a report of
zeroes is a to-do list rather than a dead end.

| To record | Run |
|---|---|
| what one object's stored cases cover | `appian-dev test -coverage expression-rules/ACME_total.yaml` |
| what one case covers | `appian-dev test -coverage -case negative expression-rules/ACME_total.yaml` |
| what one run of a model covers | `appian-dev test -coverage process-models/ACME_Intake.yaml` |
| what a transcript's pages drove | `appian-dev itest -coverage itests/smoke.itest` |

**The headline is objects touched, and the ratios under it are never blended into one percentage.** A
span and a decision edge are not units of the same thing, and a single figure over them would move when
an expression was rewritten or a gateway added and nobody changed a test:

```
2 of 5 objects · spans 554 of 1239 · branches 8 of 51
models 1 of 3 · nodes 3 of 14 · edges 2 of 15 · decision edges 1 of 8
```

A **branch** is an argument some decision may decline to evaluate — an `if`'s other arm, a case nobody
matched — which is the number that says whether a test exercised an object or merely rendered it.
**Decision edges** are the headline of the process half for the same reason: most nodes in a real
application have exactly one outgoing edge, so a node ratio and an edge ratio move together and neither
says what a test case bought.

**Every denominator comes from the branch's own text as it stands now**, never from the recording. So an
object whose expression changed since the run that reached it is reported as **stale**, which is the
*opposite* claim from uncovered: a run did reach it, and re-recording brings it back in. Rows naming an
object the branch no longer holds are counted apart for the same reason.

**A path argument means one of two things, decided by what it names.** Naming a **run** — a transcript
or a process model — narrows which readings the report is made of, so `coverage itests/smoke.itest` is
what that transcript covered across the whole branch. Naming an **object** narrows what the report is
*about* and keeps every reading, because the question "what covers this interface" is answered by a
transcript that reaches it as much as by its own cases. A directory takes everything under it on both
axes. A path that names nothing this branch holds is **refused, exit 2** — a report of zeroes over a
mistyped path would be true of nothing.

**`-gaps`** attributes each covered object's uncovered regions, largest first, as file positions to open
— what to write the next case about. Regions no input could close are left out (a deferred rule input,
an input toggled off, a save target nothing could have written through). It parses every covered
expression a second time, which is why it is a flag.

**`unfired save` is the one gap with no size, and it comes last.** A component whose save target no save
ever reached — a field nothing clicked, rather than text nothing ran. It is reported only for an object a
**transcript** drove, because `test -coverage` renders and posts nothing, so a save a stored case did not
fire is not one any case could fire. Close it with a step in the transcript, not a test case. The ratio
of the same finding is on the headline: `… · 7 of 12 saves offered, 3 fired`, where offered-but-unfired
is the gap a span count cannot show, since a `saveInto`'s target tree is written down whether or not
anything ever wrote through it.

**Two things it cannot tell you, and says so rather than reporting a zero.** Expression coverage *inside*
a process model is not measured — the runtime files every expression a model evaluates under one empty
name, so those readings collide and are dropped; what a model's run earns is its nodes, its edges, and
the rules and interfaces it called, each under its own name. A record type's inline expressions go the
same way. And a span dropped that way is **not a number this report carries**: the drop happens as the
file is written and nothing about it survives, so the producing command's own log line is the only place
one is counted.

**`-from itests|cases|all`** narrows to one producer; `all` is the default. **Exit status is 0 for a
report, whatever it says** — nothing here is a finding, and a branch with no recorded coverage has not
failed. 2 is a report that could not be made: a path naming nothing, an unreadable branch, a `-from`
this verb does not take.

### `tour` — will the handover work

The one verb here that takes **tour names rather than paths**, because a tour is not an object file —
`appian-dev tour 'recent change'`, no `.yaml` and no directory. With no name it checks every tour the
branch holds.

```bash
appian-dev tour
appian-dev tour 'recent change'
```

Two halves, both offline. The **grammar**, so an unknown key or a missing `say` is a line number
rather than something the developer finds on arrival; and **every object a step names**, resolved
against the branch's merged graph, so a mistyped name is caught here rather than becoming a camera
that does not move.

```
.devmcp/tours/recent change.yaml — "What changed in case reassignment" — 3 steps, 1 not resolved
.devmcp/tours/recent change.yaml:5: error [tour:object] no object named "CM Reasign Case" is in this application
1 tour, 3 steps, 1 error.
```

A `type` that disagrees with the object actually found is a **warning**, not an error: it narrows a
match and never vetoes one, so the tour still runs and only says the wrong thing about what is on
screen. On a branch with no checked out graph the object half **says it did not run** rather than
reporting every step as missing — one honest abstention instead of N wrong findings — and the grammar
is still checked.

What it cannot answer: whether the view draws a box for an object that exists but is not on the map,
and whether the sentences are true. Writing the tour, and what makes one worth reading: `tours.md`.

### `support` — the applications this branch depends on

A branch is work on **exactly one application**. A name that lives in another one — a `rule!`, a
constant, a record type's uuid — has nothing in the branch to resolve against, and the only advice
anything could offer was "check out the application that owns it", which no branch can carry out: a
checkout covers one application, so the reference would be unresolved there too. A **supporting
application** is that advice carried out without a second branch: the whole dependency application,
read out of an environment and kept beside this branch under `.devmcp/supporting/<slug>/`, where
`check` and the local runtime resolve names against it.

```bash
appian-dev support                              # what this branch holds, and how old each copy is
appian-dev support list                         # the same request, with the action named
appian-dev support -on env:dev                  # ...and which copies dev has moved away from
appian-dev support add "ZZ Shared Utilities"    # pull one in, by name or by uuid
appian-dev support add -missing                 # pull every application check -on names
appian-dev support refresh                      # re-read every copy; or name one
appian-dev support remove zz-shared-utilities   # delete a copy
```

**A copy is not work.** No path under `.devmcp/supporting` can appear in a status, a diff, a merge or
a delete plan, so a copy is never pushed anywhere and is never part of what this branch changed. That
is structural rather than a file permission: editing an object inside a copy is not refused by the
filesystem, it simply changes no application anywhere, and it makes every answer this branch gives
about that object a claim about a version no environment holds. The pull records what each file
hashed to, so the listing names an edited or a deleted file by path rather than resolving against it
quietly — **`EDITED since`** and **`GONE since`** lines, with the paths, not a count.

**A copy is not synced.** It is the version of the other application that was read at the moment it
was pulled; nothing advances it behind you. `refresh` is how one is re-read, and the listing says how
old each is and which environment it came from — one fact about how much to trust an answer, which is
why they are on the same line.

The age is only a proxy, though, and the thing most likely to be wrong with a copy is invisible to it:
nobody edited the copy and the **application** moved on. **`support -on <env>`** is the measurement.
It compares every copy against that environment and names, per copy, the objects it holds that the
environment now holds **differently** (`CHANGED`), the ones the application has **gained** that the
copy does not hold at all (`ADDED`), and the ones the reading could not decide (`UNDECIDED`). It reads
the environment's design and none of its data, and it writes nothing, so it is safe to repeat. It is
not part of `check` because it costs an environment reading per copy and `check` runs in a loop.

A copy that could **not** be compared says `NOT COMPARED against <env>: <why>` — never an empty list,
because three empty lists are exactly what a copy the environment agrees with has. With `-on` naming a
site the copy was not pulled from, each copy's block says where it *was* pulled from first: every
difference below that line may be between the two sites rather than a change since the pull.

**`add`, `refresh` and `-on` read an environment**, so they need the running appian-dev server — that is
where the session is — and they refuse with nothing running, the way `rebase` does. Which environment:
**`-on`** if given (`env:<name>`, a configured name, or `origin`), else wherever that copy was pulled
from last time, else the one this branch was checked out from. The listing and `remove` are this
branch's own directory and need no server at all.

**The listing is the default action, and `support list` is the same request with the action named** —
there is one implementation, so the two spellings cannot drift. Prefer the explicit one in a script
or a tool call: a bare verb's default is a thing that can be argued about later, and a named action
is not. The actions are `list`, `add`, `refresh` and `remove`; anything else is refused and the
refusal names all four, so a guessed `support ls` is told the word it was reaching for.

An application is named by **uuid or by its name on the environment**, and a name matching two
applications is refused rather than guessed; a copy already held can also be named by its slug.
**`-as <name>`** supplies the name for an application given by uuid that the environment's own
application list does not return — the name is what the slug is made from, so without it such a copy
would have nothing to be called. **`-missing`** is the other way in: it runs the same lookup
`check -on <env>` runs and pulls every application the environment says is holding a reference this
branch cannot resolve. So the sequence that gets a branch's unresolved names accounted for is
`check -on <env>`, then `support add -missing`.

Exit status is **0**, **1** when a pull failed or a copy could not be **compared**, **2** when it
could not run. A copy that *is* stale is **0**: that is the designed state and not a finding, and
`check` is the verb a loop reads for a verdict. Read the lists, not the exit code.

**A copy answers names.** `check` and the local runtime resolve against the copies beside the branch,
**the branch's own objects first**, so a copy can never shadow a name this branch holds. A `rule!` or
a `cons!` that lives in a dependency resolves here instead of reporting as *not checked* — and a run
that leaned on a copy **says so after the summary**, naming the copy and the names that came out of
it. That line is there because the absence of a finding is the problem: a verdict resting on three
other applications reads exactly like one about this branch alone, and nothing else in a green report
would say which it was.

Two things turn such a run red or uncertain, both about the copy rather than about any object in the
branch:

- a copy a name resolved out of that has been **edited, or had an object deleted**, since it was
  pulled — `error [supporting:edited]`, naming which names came out of it and which files moved. Those
  answers are about a version no environment holds, so the green check proved nothing about them.
  `support refresh <slug>` replaces the copy and discards the edit.
- a directory beside the branch that **cannot be identified** as a copy — `unknown`, because no name
  resolves against it and a reference into the application it was meant to hold still reports as
  unresolved with nothing saying why.

**`check -on <env>` names this verb as the remedy.** A reference the environment says is held by
another application prints `appian-dev support add "<that application>"` — or `support refresh <slug>`
when a copy of that application is already held, which means the copy is simply older than the object.
A **rebase does not touch a copy**: it advances this branch's own objects and then names every copy it
left behind.

A copy is also still something to READ. Read and Grep it to see what the rule in the other
application actually does, what a constant's value is, and what fields a record type you cannot check
out has.

## Merging, Conflicts, and Drift

`merge_branch` reports one outcome per object:

| Outcome | Meaning |
|---|---|
| `merged` | Written to the server. |
| `created` | A draft became a real object; the result carries its new uuid. |
| `partial` | The server's copy also changed since checkout, and both sides changed some of the same fields. Every field only one side moved is merged into **your file**; each field both moved is written into your file as a diff3 **conflict marker block** — `<<<<<<<` this branch's value, `\|\|\|\|\|\|\|` the merge base's, `=======`, the server's, `>>>>>>>` — at column 0. **Nothing is written to the server**, and the file does not parse until you resolve it. See *Resolving conflict markers* below. |
| `conflict` | The server's copy also changed since checkout and the fields could not decide it (or a version-locked write was refused with 409). Nothing was written, to the server or to your file. |
| `validationError` | The content was rejected — the file, or the server. The detail says why. Fix the YAML and merge again. |
| `unchanged` | The destination already has exactly this version, so nothing was written. Only a `branch:` destination reports it: an environment merge compares versions and writes anyway, a branch merge compares the two files. Not a failure and not work — a report counting it as merged would claim the other branch changed. |
| `deleted` | The object was removed from the server, because its file was removed and you named it in `deletes`. The detail says where the copy went. Its own outcome, not a flavour of `merged`: a merge can be read back and this cannot. Also the outcome for an unmerged draft whose file is gone, which is a discard — the detail says nothing was destroyed remotely. |
| `error` | Could not be attempted (unresolved draft reference, transport failure, a refused delete). |

One entry per object, however many passes the call took, and one further field on each: `outstanding`
counts the parts of that object still in the local file. It can be non-zero beside `merged` or
`created` — that is the point of it, and it is the field to read rather than the wording of `detail`.
Alongside the results, `passes` is how many rounds the whole call took.

### Where a merge goes

`to` takes the same four spellings `against` takes, and writes two different kinds of place:

| `to` | Where the work lands | What it costs |
|---|---|---|
| `origin` (the default) | wherever this branch was checked out from — an environment, or the **parent branch** for a branch made from a branch | a request per object; applied, not reversible |
| `env:<name>` | a named environment | the same |
| `branch:<name>` | another branch checked out on this machine | a file copy per object; no session, no password, no network |
| `base` | refused — it is this branch's record of what it checked out, not somewhere to write | — |

**A merge to a branch copies; a merge to an environment applies.** Everything under *What a Merge
Already Proves* in `change-review.md` — the re-checkout, the server-assigned uuid, `branch_status`
reporting `same` afterwards — is true of an environment merge and false of a branch one. To a branch:

- **Neither branch's merge base moves.** Nothing is re-checked-out on either side, so this branch
  still reports `localModified` and the target now reports `localModified` too. What arrived there is
  work that branch owns, and *its* merge onwards is what applies any of it.
- **Nothing is validated and no uuid is minted.** A draft crosses as a draft, under the same local
  id, and the target still has to create it. `passes` is always none.
- **A deleted object arrives as `pendingDelete`, not as a deletion.** The target can `revert_object`
  it: its own merge base still holds the bytes, and no site has been touched.

So a branch destination is the cheap way to hand work over, get a second opinion, or park it — and
the way to answer "what would this bring in" first is `diff -against branch:<name>`, the same words.

From a terminal, offline, the destination is **required** and only the branch one is accepted:

```bash
appian-dev merge -to branch:Review                       # every changed object
appian-dev merge -to "branch:Review Copy" 'ACME_*.yaml'   # only what the pattern names
appian-dev merge -to branch:Review -with-deletes         # also carry what was deleted here
appian-dev merge -to branch:Review -force                # where the target changed the same object
```

There is no default `-to`: a forgotten argument that fell back to `origin` would write a site. An
`env:` or `origin` target is refused by name — that merge needs the session the running server holds,
so it is `merge_branch` or the Merge button in the web UI, both of which say what they are about to
do. Objects deleted here are reported and left alone unless `-with-deletes` is given.

**A changed security default is refused until you confirm it.** An edit to a kind's default in
`security.yaml` reaches every object of the kind with no entry of its own, so the merge refuses each such
object, naming how many objects the change reaches, until it is asked again with
`-with-security-defaults` (`withSecurityDefaults` on `merge_branch`). Show the developer the list before
you confirm it. See `security.md`.

**A merge to an environment writes two independent objects at once by default.** `-workers N`, or
`APPIAN_DEV_MERGE_WORKERS` in the server's environment, sets how many, 1 to 8; `-workers 1` writes
one at a time, and `merge_branch` and the web UI always take the server's setting. The results, their order and the files left behind are the same
either way; only the wall time differs. Leave it alone unless the site is struggling: they are small.

**A merge to an environment records the table changes it ran in `schema-changes.sql`.** When a
merge creates a database-backed record type's table, adds a database field or removes one, the site
runs DDL, and the merge appends the exact statements to `schema-changes.sql` at the branch root —
under a header naming the environment and time, each script captioned with its record type, field,
table and database type. It is the **dev site database's own SQL** (MariaDB on a cloud site), as the
platform generated and ran it, never derived from the local store. It is the **schema half** of the
SQL a release ships beside its export package: data a release has to migrate or seed is not in it.
Append-only, in the order the statements ran, so it is an accurate running script; a merge that
fails part-way has still recorded what ran before it stopped. A merge to a `branch:` runs no DDL and
records nothing. The merge report and `merge_branch` say how many statements were recorded; a
script the site says failed part-way is kept commented out under `FAILED`, and DDL that could not be
written to the file is printed in full and fails the run. It is not a design object — `check` and
`branch_status` ignore it — and it is yours to commit with the branch and to edit when assembling a
release.

**`-dry-run` decides the whole merge and writes none of it.** What it prints is what the merge
itself would print — which objects would be carried, which would be merged field by field, which
would be left holding conflict markers, and how many fields each of those is — so it answers "what
would this do" with the merge's own decision rather than with a comparison of the two sides. The exit
status answers it in one number: **0** if everything named would go in cleanly, **1** if something
would not.

```bash
appian-dev merge -to branch:Review -dry-run              # decide it all, write nothing
appian-dev merge -to branch:Review -dry-run 'ACME_*.yaml' && appian-dev merge -to branch:Review
```

Between two branches only; not supported with an environment on either side yet. `diff -against`
is still the way to see *object differences* — the difference is that `diff` compares and `-dry-run`
adjudicates, so a conflict is something only `-dry-run` can tell you about in advance.

### Working out who changed what

`branch_status` gives each object a state:

| State | Meaning |
|---|---|
| `same` | The file and the comparison target's copy agree — whatever either of them did to get there. Two branches that made the identical edit are `same`, not `both`. |
| `localModified` | You changed it; the comparison target did not. |
| `targetModified` | The comparison target changed it; you did not. |
| `both` | Both changed — a conflict. |
| `localNew` | A draft the server has never seen. |
| `pendingDelete` | The file is gone, so the next `merge_branch` offers to delete the object. `revert_object` brings the file back instead. For an unmerged draft the same state means it will simply be discarded, with nothing to confirm and nothing to bring back. |
| `moved` | The file is gone from its recorded path, and a file of the same kind under the same name, which the branch has no record of, is elsewhere in it. Nothing will be deleted; the detail names both paths. |

It also reports a **validity** axis, separately: a file can be edited *and* broken, and those are
two different facts.

**A role map changed on the site** reads as `targetModified` (or `both`) with `siteRoleMapChanged: true`
against `origin` or `env:` — role maps carry no version, so no other reading can see it. Merging that
object writes the branch's role map over the site's and its result says `siteRoleMapReplaced: true`;
`rebase` takes the site's into `security.yaml` instead. See `security.md`.

Every one of those states is *relative to a side*, and which side is `against`. `data=true` extends
the reading to runtime data and needs an environment, so it implies `against=origin` unless you name
one — that is the expensive one, and it belongs to `push_data` (`appian-server` skill).

### Which side you are comparing with

`against` takes one of four spellings, on `branch_status`, on `diff` and on `appian-dev diff`:

| `against` | The other side | Cost |
|---|---|---|
| `base` | the version this branch checked out | two file reads per object, exact |
| `branch:<name>` | another branch on this machine, spelled as `appian-dev branch list` spells it | the same |
| `origin` | wherever this branch was checked out from, **as it is now** | one request per object |
| `env:<name>` | a named environment, as it is now | the same |

**`base` and `origin` are different questions.** The merge base is origin *as of checkout*; origin is
origin *now*. So `localModified` against `base` means "I edited this" and against `origin` means "I
edited this and nobody else did". `base` is also the one target that can never report
`targetModified` or `both`: its other side is the version you checked out, which cannot have moved.
Under the other three it can, and what it means differs — a save somebody made to a server under
`origin` or `env:`, a colleague's local edit under `branch:`.

The **default follows what the reading costs**, which means it is not the same everywhere:

- `branch_status`, over every object, defaults to `base` — the free one, since asking a server about
  a whole application is a request per object.
- `diff`, over one object you named, defaults to `origin` — you are already asking about one thing,
  and drift is usually the reason.
- `appian-dev diff` defaults to `base`, because `base` and `branch:` need no server, no session and
  no password at all. It is the only one of the three a developer with no VPN can take.

The answer always states which target produced it, so a report can be read without knowing what was
asked for. Two retired spellings are still accepted and no longer listed: `checkRemote=true` means
`against=origin`, and `environment=<name>` means `against=env:<name>`. Passing either *with*
`against` is refused rather than guessed at.

Two limits to hold, both about `branch:`:

- **The report is keyed on *this* branch's objects.** An object the other branch has and this one
  does not is not reported at all — "what would merging from that branch bring in" is a different
  question and nothing here answers it yet.
- **`branch:` needs the other branch checked out on this machine**, and named as
  `appian-dev branch list` names it. A branch that is registered but never checked out is refused,
  rather than reported as an application whose every object went missing; so is this branch itself,
  since comparing it with itself reports everything identical and says nothing.

```bash
appian-dev diff                                   # what I changed, offline
appian-dev diff -against branch:Review            # what the two branches disagree about, offline
appian-dev diff 'ACME_*.yaml' -against "env:MattCP 8"
```

### Rebasing: advancing the merge base

A branch checked out a fortnight ago is comparing everything it does against a fortnight-old version
of the application. Every object somebody else has changed since reports as `targetModified`, every
merge of one of those goes through a conflict, and `diff -against origin` shows their work mixed in
with yours. The state is honest and it decays: the longer a branch runs, the less of what it reports
is about the branch.

`rebase_branch` (`appian-dev rebase`) moves the branch onto origin as it is now, object by object,
keeping the branch's own edits:

```bash
appian-dev rebase              # onto origin, cheap reading
appian-dev rebase -exact       # the expensive reading, object by object
```

```
rebase_branch  branch="ACME"           # exact=true for the expensive reading
```

There is no target and no selection. Origin is the only thing a branch can be based on, and a rebase
of some of the objects would leave the branch based on two different versions at once.

| Outcome | What happened to that object |
|---|---|
| `unchanged` | Origin has not moved it since the merge base, so it was already current. On a steady branch this is nearly every object, and neither report lists them individually. |
| `fastForward` | The branch had not edited it, so the file and the merge base both became origin's copy. Nothing of yours was at stake. |
| `merged` | Both sides had moved it and the three-way decided every field. Your edits and theirs are both in the file. |
| `resolved` | A conflict an earlier rebase handed back has been resolved here, against the version origin still holds, so **the merge base advanced and the file was not touched**. This is the outcome that finishes the resolve-and-rebase-again loop; there is nothing new in the file to review. |
| `conflicted` | The fields both sides moved were written into the file as **conflict markers**, and **that object's merge base did not move**. |
| `skipped` | Not acted on, and the detail says why — an unresolved conflict already in the file, a staged delete, or a reading that could not decide it. Not a failure; a staged delete is an ordinary state of a working branch. |
| `error` | It was acted on and it failed. The detail carries the reason. |

Both spellings treat `conflicted` and `error` as findings — exit 1, and the tool result comes back
as an error — and `skipped` as neither.

Six things to hold:

- **Nothing is written to the environment, ever.** The engine is handed a reader and not a client, so
  there is no call in it that could write. A rebase is therefore allowed against a **read-only**
  environment and from an environment where merges are a human's job — and on a branch tracking
  production it is the one gesture of the three worth having.
- **Only tracked objects, and only where origin moved.** An object origin has not touched is already
  based on origin's current version whatever you did to it, so a rebase leaves it alone rather than
  overwriting your work for no reason.
- **A role map origin changed comes in like a field.** It goes into the merge base and into
  `security.yaml` — unless you had edited that object's entry too, which is kept, and the detail says
  the next merge writes yours over origin's.
- **A conflicted object keeps its old base.** Markers are not a version of the object, so advancing
  past them would leave `merge -abort` restoring a file whose base had moved underneath it. Resolve
  the markers and rebase again — that object comes back as `resolved` and advances then, whichever
  side you kept, and the rebase does not read your resolution or merge it again. What it checks is
  that origin is still at the version the markers were written against; if somebody has saved it
  again since, you get a fresh set of markers over the newer version instead, which is the honest
  answer. `appian-dev merge -abort` undoes the whole thing if you would rather not deal with it now.
- **It needs the running local server**, because reading origin needs the session and that is what
  the server holds. `appian-dev rebase` posts to it rather than contacting the environment itself;
  with nothing running it refuses and says so. The reading is the cheap one by default — one request
  for the application, not one per object — and `-exact` / `exact=true` forces the expensive one,
  for the same reasons `branch_status` offers it.
- **It advances this branch's own objects only.** The supporting applications beside it are not
  re-read — a copy is somebody else's application as of the moment it was pulled, and nothing re-reads
  one unasked — so a branch is current afterwards while its dependencies are exactly as old as they
  were. A run that leaves any behind **names them** rather than letting a successful rebase imply the
  whole directory is current; `support refresh` is what re-reads them.

**A child branch is refused.** Its origin is its parent, and advancing the base to the *site* would
carry it past work the parent has not merged — silently, since a fast-forward has nothing to conflict
with. `appian-dev merge -from branch:<parent>` is what brings a parent's changes down, offline.

When to do it: at the start of a task on a branch that has been sitting, and again after somebody
deploys. Doing it first is what makes the conflicts you then see be about your change.

### Resolving a conflict

1. `diff` with `attribute=true` — it says **which side moved each field**, by comparing both against
   the version you checked out. Fields only the server moved are safe to take; fields only you moved
   are safe to keep; the report names the few that are genuinely contested. Every kind is attributed,
   including a record type, a group and a folder: the third version comes from the copy of the
   checkout the branch keeps on disk, so it costs no request and needs no version history. The one
   thing that stops it is a branch checked out before that copy was kept — the report says so, and
   names checking out again as the fix. It needs a side that has moved, so it wants `origin` or
   `env:` — against `base` there is no third version to attribute anything to.
2. Then choose: fold the server's changes into your file and merge; or `merge_branch force=true` to
   take yours wholesale; or `revert_object` to take theirs and lose your edits.

Never reach for `force=true` before looking at the diff. It overwrites whatever someone else did.

If the conflict is on an object you never touched in this session, the branch is **behind** rather
than contested, and *Rebasing* above is the shorter way through: bring origin's version in first, and
what the merge then reports is about your change.

### Working in a branch with markers in it

A merge that reports `partial`, a rebase, or a `merge -from branch:<parent>` can leave conflict
markers in a file, and the branch stays that way until you resolve them. **`appian-dev status` is what
says so**, with the incoming version and the two ways out: edit the file until it reads as an object
again, or `appian-dev merge -abort`.

**Resolving conflict markers.** Each block is one field both sides changed, and the text after each marker names its side:

```yaml
<<<<<<< this branch
description: Ours.
||||||| merge base
description: What was checked out.
=======
description: The server's.
>>>>>>> mattcp8
```

Keep the version you want — or write a combination — and delete the four marker lines and the
versions you did not keep. The lines between the markers are already indented for where they sit, so
what is left parses. Then **verify**: `appian-dev check <file>` exits 0 once the file is an object
again, and `appian-dev status` stops listing it as conflicted; merge again to send the result. To give
up instead, `appian-dev merge -abort <file>` puts the file back exactly as it was before the merge.

The other verbs keep working on it, deliberately — resolving a conflict means editing until the file
reads right, and running the object is how you confirm that BEFORE the merge is finished. What each
says about a marked file:

| Verb | Over a conflicted object |
|---|---|
| `check` | **Exits 1.** The one verb that refuses: the parse finding reads as the conflict, not as a YAML mistake you made. |
| `lint` | A **warning** naming the conflict, and exit is unaffected. Without it the object would be skipped silently — a marked file has no expressions in it, so a conflicted branch would lint clean. |
| `test` | The object's cases are a **not run** whose reason is the conflict, and the conflicted paths are named under the summary. Under `-on <environment>` or `-on merge-base` the verdicts are real and are about a different copy, which the line says instead. |
| `itest` | The branch's conflicts are named under the summary. A page built from a marked object **cannot render**, so it reports as a `broke` about a missing component — which without that line reads as a stale transcript. |
| `diff`, `revert` | Refused, and say why. The incoming half of the markers exists nowhere else, so `merge -abort` is that undo. |
| `fmt` | Refuses that file, naming the conflict and how to resolve it, and writes nothing to it. |

None of the four counts a conflicted object as work absent, which is the point: a clean-looking
report over a half-merged branch is the failure worth designing against.

## Non-Obvious Behaviors

### Process models
- `errorAlertGroupUuid` is required at create — `appian-dev new` and `new_object` both ask for a
  group for this reason. It is the group's **uuid**, typically the application's administrators
  group, which `appian-dev uuid "<PREFIX> Administrators"` prints; `appian-dev new` defaults it from a
  group the branch already has.
- A process model cannot be moved between folders through this API. `parentFolderUuid` is reported
  but not settable, and a new one must be told its folder with `-folder`.

### Record type relationships
- Both sides must be declared: MANY_TO_ONE on the table holding the foreign key, ONE_TO_MANY on the
  referenced table.
- Both record types must exist **on the server** before a relationship between them can be written,
  because the server validates each end's field uuid against the record type that owns it. That is
  the server's rule, not yours to sequence: declare the relationships whenever you like and make
  **one** `merge_branch` call. It dispatches the record types in dependency order and then goes
  round again over whatever came back outstanding, so the relationships land in the second pass —
  see Drafts, local ids, and merge order in [branch-basics.md](branch-basics.md). A relationship still in the file when the call returns is a
  report to read, not a second call to make: what ends a merge outstanding is a reference to an
  object you did not include in it.
- Write both ends and the target by name — `sourceRecordTypeField`, `targetRecordTypeField`,
  `targetRecordType` — which is how a checkout writes them, and let the merge resolve them. The
  `…Uuid` keys are only for a system record type, one the branch does not hold, or a name two record
  types share. See Naming a Sub-Object Instead of Its UUID in [branch-basics.md](branch-basics.md).

### Querying with relationships
A query naming related fields names them through the relationship, by name: the relationship's name
from the base record type's file, and the field's from the related one's. Open both.

```
'recordType!Case.fields.id',
'recordType!Case.relationships.status.fields.label'
```

A field name taken from the wrong record type fails with "field was invalid".

### Record type sub-objects
- A view's identity is its `urlStub` — record views have no uuid in this API.
- An action's `icon` is a Font Awesome hex code (`"f044"`), not a name.
- `contextExpr` keys must match process model parameter names, case-sensitively.
- RELATED_ACTIONs surface on record views, not on custom `a!gridField` grids.
- View **order** is read faithfully and never re-applied on merge. Reordering in the file does
  nothing, and appian-dev cannot reorder them; the reorder tool is DevMCP's (`appian-server` skill).

### Connected systems and integrations
The `schema` field in the file is the form descriptor for the object: each entry a key, label, type
and allowed values. It is read-only, and it is exactly what tells you which `properties` keys are
legal. Read the schema in the file, set `properties` in the same file, merge. If you change a
discriminator (an `authType`, an operation), merge and check out again — the server derives a different
schema.

**An HTTP connected system's authentication goes in one edit**, because the merge that sets `authType`
is refused unless the same edit sets that type's required keys ("Missing required properties: …"), and
the skeleton from `new connectedSystem` holds only `baseUrl` and `authType`. The `authType` values and
their keys, from the plugin's descriptor (secrets marked *secret*; `?` is optional):

| `authType` | keys |
|---|---|
| `None` | — |
| `API Key` | `apiKeySendAs` (exactly `Header` or `Parameter`), `apiKeyName`, `apiKeyValue` *secret* |
| `Basic` | `username`, `password` *secret*, `isPreemptive`? (defaults to true) |
| `AWS Signature V4` | `accessKeyId`, `secretKey` *secret*, `awsRegion`, `awsService` |
| `Google Service Account` | `clientEmail`, `privateKey` *secret*, `userEmail`?, `scope`? |
| `OAuth 2.0` | `clientId`, `clientSecret` *secret*, `authUrl`, `tokenUrl`, `scope`? |
| `OAuth Client Credentials Grant` | `clientId`, `clientSecret` *secret*, `tokenUrl`, `scope`? |
| `OpenID Connect` | `clientId`, `clientSecret` *secret*, `tokenUrl`, `scope`? |

```yaml
properties:
  baseUrl: https://api.example.com
  authType: API Key
  apiKeySendAs: Header
  apiKeyName: X-API-Key
  apiKeyValue: replace-on-each-environment
```

Spell `apiKeySendAs` and every other value with a fixed list exactly, case included: the merge refuses any
other spelling and names the values it takes. (An older plugin stored anything but `Header` as `Parameter`
with no error, so on a site that has not been updated, read the file back after the merge.) A secret written here is written to the site as given and reads
back masked (below); a real key belongs to each environment, set there by whoever holds it.

Properties marked `isExpressionable` accept SAIL. For a literal string, quote it inside the
expression: `'"my value"'`, not `'my value'`.

### Connected system secrets
A credential property reads back as the literal `"********"`. Writing that mask back is safe — the
server strips masked values before merging, so an untouched round trip preserves the stored secret.
To change a secret, replace the mask with the new value. There is no way to read the current one.

**After the first merge the file holds the mask, not what you wrote**: the merge writes the site's answer
back. So a placeholder you wrote (`replace-on-each-environment`) is stored on the site as written and is no
longer in the file, and a text replace of it afterwards matches nothing and changes nothing. To set the real
value, put it in place of `'********'` itself and merge that one object. Since nothing reads the secret back,
the proof that it took is a call that succeeds — `appian-dev test -adhoc -on remote` over one of its
integrations; a wrong key usually answers 401.

### Driving a page
Two surfaces, and they render different things — the commands are in `local-testing.md`.

- **The local renderer** serves the page from **the files on disk**, with no Appian server involved.
  That is the one that tests a change you have not merged, and the reason the loop has a run step in
  the middle of it rather than only after the merge.
- **The environment proxy** renders the **environment's own copy**, and its buttons fire the real smart
  services. It needs a writable environment and a render session a person opens; `list_renderable_pages`
  is the tool that addresses it (`appian-server` skill).

## Error Patterns

- **`validationError` on merge** — the content is wrong, and nothing was written. The detail carries
  either a local finding or the server's message. Fix the YAML; do not retry unchanged.
- **`merge the drafts it references first`** — a membership problem, not a content problem and no
  longer an ordering one: the named draft was not in the merge set. Merge it too — a `merge_branch`
  with no `uuid` covers both.
- **Expression evaluation errors on an `isExpressionable` property** — you probably need to quote a
  literal string value.
- **`conflict`** — someone else changed the object. Diff before deciding.
- **Validation errors after renaming an input** — a renamed or removed `inputs` entry breaks every
  `ri!` reference to it, in this file and in others. Grep for the old name. `check` catches the arity
  half (a positional `rule!` call with the wrong number of arguments) but not a call naming an input
  that no longer exists.
- **A finding that says *not checked*** — the answer is not this branch's to give. Read it and
  decide; do not treat it as either a pass or a failure.
- **`HTTP 401` on a read of the environment, with a session cached** — an **ended** browser session,
  not a bad credential. The error says so when it is one ("the browser session being replayed here was
  rejected"), and the fix is another `appian-dev login "<environment>"` — no password, no environment
  setting and **no server restart**: the running server re-reads the replaced session file on its next
  request. Do not go looking for an auth problem, and do not offer a restart as the remedy.
- **`carries no CSRF token`** — the server is reaching the environment with a browser session someone's
  login saved, and that capture came without the CSRF cookie. Appian answers a POST with no
  `X-APPIAN-CSRF-TOKEN` header `401` even when the session cookie is good, so this session reads
  everything and writes nothing. **You cannot lift this and retrying will not change it**, but it is not
  a permission: the fix is another `appian-dev login "<environment>"`, which the human completes in a
  browser and which captures a complete session. Adoption itself is no longer a gate — a write through a
  browser-captured session is allowed, because the login was the consent — so a refusal naming a
  `-allow-adopted-writes` flag is a message from an old build, and that flag no longer exists. The other
  way forward the message names is the environment's own password: in the browser UI, or
  `appian-dev login -password "<environment>"`, which reads it from stdin at a terminal. Not something to
  run for them: no tool or verb here takes a password as an argument, because a password passed to a tool
  would be in this conversation's transcript. Everything local (`check`, `lint`, `test`, `itest`, a local
  render) is unaffected, so keep working.
- **An environment with no credential at all** — a different thing, and this one has a fix you can run:
  `appian-dev login "<environment>"` opens a browser, the human completes the sign-in, and the session is
  cached for the server to pick up on its next request. Running it is not overstepping — a browser
  login cannot be completed by an agent, so the most it can do is put the window in front of the
  human. Tell them it is waiting. It exits non-zero if the captured session is not one the environment
  can use, and the message says which mismatch it was; that is not a retry.
  The other route is `appian-dev login -password "<environment>"`, which prompts for the password at a
  terminal and hands it to the local server — **for the developer to run, not you**: it reads the
  secret from stdin precisely so it never becomes an argument, and there is no tool form of it.

## When Something Cannot Be Done Here

Not every operation is a file, and not every operation exists at all. When you hit one, stop
retrying and surface it.

- **A branch cannot write it** — document bytes, record events (the file shows them, read-only), view
  order, portal publish, application membership, the authoritative dependents list, the server's
  rows. Security is not one of these: it is `security.yaml`. Those are the
  `appian-server` skill, and they are operations rather than gaps.
- **The kind does not check out** — AI agents, robotic tasks. They are in the graph but have no file.
  Decisions and AI skills are not in this list: both check out and both can be edited.
- **The kind checks out and cannot be created here** — an AI skill. The file merges once the object
  exists; the object itself has to be made in the service that holds it, and then the branch checked
  out again to get its file.
- **The collection is read-only** — data types, data stores, PHQ dashboards and reports. The file is
  yours to read; `check` refuses an edit to it (`checkout-only-kind`), naming the designer.

When surfacing a manual step:

- State the action clearly ("Create an AI skill in Appian Designer, then check the branch out again").
- Provide the values already generated (uuids, names) so it can be completed without rediscovering
  them.
- Continue with the rest of the plan. Don't block on one unsupported operation unless later steps
  depend on its output.
