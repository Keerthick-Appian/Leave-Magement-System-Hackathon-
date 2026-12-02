# Building an Application in Parallel

How to split a large build across child branches worked on at once, each by its own subagent. Read it
for an application several times the size of a typical one — several hundred objects in areas that can be
built independently — and you mean to hand them out. **An application of a hundred or so objects is built
faster and cheaper by one agent** (`build-playbook.md`): in the bench's runs the split builds took as long
and cost more, because every subagent reads the spec and this skill again.

## In one screen

1. **Stubs first, in the parent, before any child exists.** Everything two areas share is written and
   `check`-clean in the parent: groups, constants, record types with their fields and relationships, and
   a stub of every rule and interface that one area calls and another writes — its final name, its
   inputs with their types, and a trivial body.
2. **One child per area**, copied from the parent with `appian-dev checkout -from <parent> -take files
   <child>`, each owning a disjoint set of files.
3. **A brief per subagent** saying what it owns, what it must not touch, what it is building, how it
   tests, and how it finishes.
4. **Children merge back into the parent** as they finish (`merge_branch` with `to: "branch:<parent>"`),
   and only the parent merges to the site.

## Why stubs first

**A name is one object.** Two children that each run `new` for the same name hold two different objects,
and the second to merge into the parent is refused. And a child cannot call a rule that only exists in
its sibling. A stub in the parent settles both before anyone starts: every child inherits the same
draft, under the same local id, so its callers resolve in every branch and the merges line up.

A stub's **inputs are its contract**. A child that changes a stub's inputs breaks its siblings' calls
once it lands in the parent. If an input really has to change, merge that child first, then carry the
change on to the others from the parent (`appian-dev merge -to branch:<child>` in the parent) and run
`check` in each before it merges back.

What to stub:

| Shared thing | Stub |
|---|---|
| A rule another area calls | name, inputs and their types, a body returning a typed null or a fixed value |
| An interface another area embeds or a page shows | name, inputs, a one-line layout |
| A process model a record action or button starts | name, its parameters, start → end |
| Record types, groups, constants | the real thing: these are data, not code, and every area reads them |
| A record type's summary view, where another area links to its records | a view naming a stub interface — `a!recordLink` to a record type with no summary view is refused, by `check` and by the site, in every child that links to it |
| The site | its pages, each pointing at its stub interface |

Getting the data and roles onto the site early pays off: a record type merged and a group with members
pushed while the children work means the first site test of an area does not wait on them.

## The brief

A subagent's brief carries what it cannot infer from the files:

- **The branch directory and its name**, and "work only there". Nothing in another branch's folder, and no
  merge to the site.
- **What it owns**, as paths, and what it may only partly edit — "only the `actions` and `views` of this
  record type; tell me if you need a field" is the shape that keeps two areas off one file.
- **The stubs it must keep**: names and inputs it may not change.
- **What to build**: the spec sections and scenarios, by id.
- **Which references to read** for its area — see the *By what you are building* map in `reference-map.md` —
  rather than the whole skill again.
- **How to test** — which personas, `appian-dev test`, a site's pages with `sail` — and how to finish:
  `check` clean, cases passing, `merge_branch` to the parent (`branch` is the child's own name, `to`
  `"branch:<parent>"`), and a report saying what it built, what it could not, and anything it changed
  outside what it owns.
- **Its own `sail` session directory.** `sail` keeps one session and one page per site name under
  `~/.sail`, so two subagents driving pages at once overwrite each other's logins and drive each other's
  pages without a word. Give each one `export SAIL_HOME=/tmp/sail-<area>` — or `--data-dir` on every
  command — before its first `sail login`.

**Split so the areas take about the same time.** The area with the most forms finishes last, and the
parent waits for it: in six bench runs the assessments area — a dashboard, three forms and a detail view —
was the critical path every time, at 13–21 minutes while the others took 7–13. Give a heavy area two
subagents, or keep its dashboard in the parent.

A lesson one subagent learns about the site — a refusal, a function that does not exist there — is worth
sending to the others while they run (`SendMessage`), rather than each finding it again.

## Generators

Write files with heredocs, several per command (`build-playbook.md` → *Writing files*); a generator is
for genuinely repetitive sets — one interface per entity, one rule per field — and never writes SAIL from
a Python f-string, whose braces and quotes SAIL's collide with. When one does pay, three things keep it
from writing a batch of broken files:

- **A file holds no uuid of its own.** A generator that reads an object's identity from a `uuid:` line
  gets an empty string, and writes it into whatever references the object. Ask `appian-dev uuid <name>`
  instead — it prints a draft's local id, which is what a reference to a draft holds.
- **Register what it wrote** with one call over the folder: `appian-dev new -adopt
  expression-rules/*.yaml interfaces/*.yaml`. Files the branch already records are counted, not refused,
  and a draft's file needs no `uuid` line — every reader takes the draft's id from the branch's records
  by path — so the same call after every run is safe. Generate no `appUuid` or `parentFolderUuid`: a draft naming neither goes in the branch's
  application.
- **Write a new object once, and edit it after it merges.** A file a generator writes from scratch is a
  create's shape, so regenerating an object the site already holds puts create-only fields back and drops
  the ones the checkout wrote, and `check` refuses both. After the first merge the generator loads the
  checked out file and changes the parts it owns — for a process model, its nodes and variables, a new
  node with a new `id` (`process-models.md`).
- **Check what it wrote** in the same command that wrote it: `python3 gen.py && appian-dev fmt && appian-dev
  check`. A generator run that is not checked is a batch of files whose first reader is the site.

## Merging back

Merge children into the parent one at a time, as each finishes, and `check` the parent after each.

**Wait for subagents by their notifications.** A background subagent's completion arrives on its own, so
do not `sleep` for it or schedule a wakeup as a fallback: in the bench runs a `sleep 600` held the parent
past a subagent that had finished, and a wakeup left over from the wait kept the session open for minutes
after the work was done. While they run, the parent's own work — the next area's stubs, data on the site —
is the better use of the time.
Merge shared objects' changes first, for the contract reason above.

A draft the parent merged to the site while a child was working comes back to that child only on a fresh
checkout. That is harmless if the child did not edit it: its merge back reports it as `unchanged`, naming
what the draft became.

An object the parent **creates** after the children are checked out is not in them, and a plain
`appian-dev merge -from branch:<parent>` in a child does not bring it: a merge carries what the source
changed, and to the parent that object is unchanged once it is merged. The run lists such objects; name
them to carry them — `appian-dev merge -from branch:<parent> constants/ZZ_NEW.yaml` — rather than
deleting the child to check it out again. Better still, create what the children will need before they
are checked out (*Why stubs first*).
