## Purpose

Accessibility auditing of Appian interfaces by inspecting SAIL parameters — `label`,
`accessibilityText`, `altText`, `labelHeadingTag` — rather than by browser or screen reader
testing. Every rule here is about a parameter's presence and value, so most of an audit is a read
of the interface's own `expression`.

## How It Works

1. **Read the interface** — open `interfaces/<name>.yaml` and read its `expression`. For an
   expression whose components are written out literally, this is the whole audit
2. **Render it, when the components are conditional** — a component built by `a!forEach`, chosen by
   an `if()`, or pulled from a rule is not auditable from the source, because the parameters that
   matter are computed. Drive the page with `sail` and read the rendered output (`--json` for the
   machine-readable form; see `local-testing.md`), or `appian-dev test -on remote` on the object as
   the environment holds it
3. **Inspect** — walk the components looking for violations of the rules in `accessibility-reference.md`
4. **Report findings** — list each violation with the component path, the rule violated, and the fix

If the interface has multiple states (create vs. edit, expanded vs. collapsed), check each state —
by reading each branch, or by driving the page into each one.

## Rules

The rules — Rule IDs, the components each applies to, and what to check — are in
`accessibility-reference.md`, grouped by component and category. Rules marked "flag for review" there
(simulated grids, signature alternatives, images of text, dynamic content order) can only be
suspected from the source or the rendered page; report them for a person to confirm.

## Audit Workflow

### Full Interface Audit

1. Find the interface — list `interfaces/`, or grep it by name. Its `uuid` is in the file.
2. Read the file's `expression` and check every component you can see against the rules in
   `accessibility-reference.md`
3. For the components the source does not settle — anything inside `a!forEach`, an `if()` branch, or
   a called rule — render the page and read the components it actually produced
4. Cover each state the interface has, whether by reading the branch or by driving into it
5. Compile findings into a table: Rule ID | Component Path | Issue | Recommended Fix

### Quick Checks (Single Component Type)

When the user asks about a specific component or rule:
1. Search the expression (or the rendered page) for that component type
2. Check only that component's rules in `accessibility-reference.md`
3. Report pass/fail with specifics

### Writing Accessible Interfaces

The rules every build applies, and when the full set applies, are in `accessibility-reference.md`
"Building vs auditing". When the user asks for an accessible interface, apply the full rule set
while writing it, including NO-DATETIME-FIELD.

## Limitations

These SAIL Testing checks cover what can be verified by inspecting component parameters. They do NOT cover:

- **Color contrast** — requires visual rendering and color analysis tooling
- **Target size** (24x24px minimum) — requires DOM measurement
- **Keyboard navigation order** — requires runtime keyboard testing
- **Screen reader announcements** — requires assistive technology testing
- **Visual inspection items** — placeholder text usage, focus visibility, content reflow at 200%/400% zoom

For complete WCAG 2.2 compliance, these programmatic checks must be supplemented with manual testing. See `accessibility-reference.md` "Manual Testing: Color, Magnification, Keyboard" for those checklist items.

**One partial exception:** if the interface is reached by a site page, `list_renderable_pages` gives a URL that renders it live. With browser tooling against that URL, some of the above become testable rather than manual — keyboard order and focus visibility in particular. Two cautions: a rendered page is the real application, so its buttons fire real smart services, and it renders the *environment's own copy*, not your edited file. Audit the file for parameters, the page for behavior.
