# Handing a Change Back: Write a Tour

A finished change still has to be explained, and prose in a chat window is the wrong shape for it: it
names objects the reader then has to go and find, in an application of a thousand of them, and the
finding is where the explanation is lost.

Write a **tour** instead — `.devmcp/tours/<name>.yaml` in the branch directory. The developer opens
it on the branch's map and is walked through the objects you want to talk about: the camera goes to
each one, your sentence sits beside it, and a double-click opens the object's own definition. The
account and the evidence for it are on the same screen.

A tour is phase 5 of the loop in `change-workflow.md`: written after the change is checked and run, before the
merge that the developer approves.

```yaml
title: What changed in case reassignment
steps:
  - object: CM Case Assignment
    say: New record type, one row per reassignment. The FK to CM Case is what makes the history queryable.
  - object: CM Case
    type: RECORD_TYPE
    say: Gained assignedTo (USER) and the ONE_TO_MANY to the new type. Nothing else on it moved.
  - object: CM Reassign Case Form
    say: The new form. It takes the case as an input rather than querying it, so the process can pass the row it already has.
  - object: CM Reassign Case
    say: Start form is the interface above; the Write Records node writes both objects in one node. This is the part worth your eye.
```

## The grammar

Top level is `title` (one line) and `steps` (a list). A step's keys are `object`, `type` and `say` —
nothing else, and an unknown key is reported with its line number rather than quietly dropped.

| Key | Meaning |
|---|---|
| `title` | One line saying what the tour is for. Shown while it runs, so the reader knows what they agreed to be walked through |
| `object` | The object's name as the graph knows it. Required — a step is a place the camera goes, so a step with no object is not a step |
| `type` | The object type in graph vocabulary (`RECORD_TYPE`, `INTERFACE`, …), for a name two objects share — an interface and a record view often do. Optional and secondary: it narrows a match, it does not make one |
| `say` | What to say at this object. Required, shown as written, never interpreted |

A `say` too long for one line wraps the way YAML wraps — indent the continuation past the key and it
is read as one sentence:

```yaml
  - object: CM Case
    say: The FK to CM Case is what makes the history queryable, which is why
      the reassignment row carries it rather than the case carrying a status.
```

**One object per step.** A sentence about three objects is three steps; the format cannot express the
alternative, because the camera would have nowhere to go.

**By name, never by uuid** — the same rule as a plan, for the same reason: a uuid in a file a human
reads is a string nobody can check by eye, and a tour whose targets are opaque cannot be reviewed by
the person it was written for. Object names as the graph knows them are in `.devmcp/objects.txt`
(`orientation.md`), which is also how to confirm a name before writing a step against it.

**A branch holds several tours at once, and the file name is the tour's name.** They are not
versions of each other, so name them for what they are: `orientation.yaml` for someone meeting the
application, `recent change.yaml` for what just landed, `assignment ownership.yaml` for a decision you
want an answer to. Spaces are fine.

## Check it before you hand it over

```bash
appian-dev tour                       # every tour in the branch
appian-dev tour 'recent change'       # one, by name — no .yaml, no path
```

Two halves, and both are answered from the files with no server running: the **grammar**, so an
unknown key or a missing `say` is a line number rather than something the reader finds; and **every
object a step names**, resolved against the branch's own graph, so a mistyped name is caught here
instead of becoming a camera that does not move.

```
.devmcp/tours/recent change.yaml — "What changed in case reassignment" — 3 steps, 1 not resolved
.devmcp/tours/recent change.yaml:5: error [tour:object] no object named "CM Reasign Case" is in this application
1 tour, 3 steps, 1 error.
```

Exit 0 clean, 1 for an error, 2 if it could not run — a name you typed that no tour answers, for
instance, which is listed with the names the branch does have.

- An **error** is something that will fail in front of the reader: a step that will not parse, a name
  nothing answers, a name several objects answer (that one names `type` as the fix).
- A **warning** is a `type` that disagrees with the object actually found. It narrows a match and
  never vetoes one, so the tour still runs — it just says the wrong thing about what is on screen.
- On a branch that has never been checked out there is no graph to look names up in, so the object
  half **says it did not run** rather than reporting every step as missing. The grammar is still
  checked.

The messages are the ones the developer would have seen in the overlay, word for word. Run this
before handing over the link below: the tour is the last artifact you produce and the only one the
developer reads first.

## Hand it over as a link

Not as an instruction to go and find a control:

```
http://localhost:8080/#/branches/<branch>/graph?tour=<tour name>
```

Use the port from `~/.appian/appian-dev-endpoint.json` (`local-testing.md`) rather than assuming
8080.

## What makes a tour worth reading

- **Say what the reader cannot see.** The file is on disk and the diff is a keystroke away, so "added
  a field called assignedTo" is already known. Why it is a USER rather than a group, and what breaks
  if it changes, is not.
- **Order it as an explanation, not as a checklist.** The data model first if the change is a
  data-model change; the thing you are least sure about last, where it lands.
- **Name the object you want their eye on.** A step is a request for attention, and four good ones
  are worth more than twelve.
- **Ask.** A tour is a reasonable place to put a question — "this is where the eligibility rules would
  go; two rules or three?" — because the reader is looking at the object while they answer.
- **Say what you tested and what you did not.** A step naming a page you drove with `sail`, or a
  transcript you recorded under `itests/`, is worth more than a claim that the change works. A step
  naming what you *could not* run — a process model, a rule with no test cases — is worth more still,
  because that is the part the reader has to check themselves.
- **A tour is written against the app as you left it.** A step naming an object that has since been
  renamed or deleted says so in place, keeping its number, so an out-of-date tour degrades legibly
  rather than misleading — but it is still worth rewriting rather than leaving.

## A tour is not the other two files

Three things in a branch hold your writing, and they answer different questions:

| | Question | Written |
|---|---|---|
| `.devmcp/plan.yaml` | what I am about to do | before the change (`change-planning.md`) |
| `.devmcp/tours/*.yaml` | what I did and what to look at | after the change, for the developer |
| `itests/*.itest` | that it still works | after the change, for the next change |

A tour that reads like a plan has not been updated; a tour that reads like a test report is not
saying the thing only you know.
