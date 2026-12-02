# Supporting Objects: Constants, Groups, Folders, Documents

These utility objects support all other Appian design objects. They are created early in the dependency order.

---

## Constants

### The Object File

`constants/CM_ADMIN_GROUP.yaml`:

```yaml
description: Reference to the admin group for visibility expressions
name: CM_ADMIN_GROUP
type: GROUP
value: CM Administrators
```

`name`, `type` and `value` are all required. `multiple: true` makes it a list constant, with a list `value`. USER takes a username; FOLDER, DOCUMENT, PROCESS_MODEL, RECORD_TYPE and other object types take the object's uuid. A GROUP constant's `value` is the group's **name**, not its uuid — the platform stores the group's internal id and reads it back as the name, which is why renaming a group does not break the constant.

The group has to exist when the constant is written, and the merge takes care of the order: a GROUP constant is dispatched **after** a draft group whose name its `value` holds, so the group and the constant that names it are one `merge_branch` call in any order. The name is matched **exactly** — the platform looks it up case-sensitively — so `CM administrators` names no group and the merge is refused with `Group not found: CM administrators`. A `USER_OR_GROUP` constant fails less kindly: a value matching no group is stored as a *username* instead, so a misspelled group name merges and reports nothing wrong.

### Types

| Type | Typical Use |
|---|---|
| TEXT | Config strings, emails |
| NUMBER | Thresholds, rates |
| INTEGER | Counts, limits, SLA days, reference-table row ids |
| BOOLEAN | Feature flags |
| DATE / DATETIME / TIME | Cutoff dates, schedules |
| USER | System accounts, default assignees |
| GROUP | Group references for security expressions |
| FOLDER | Target folders for uploads |
| DOCUMENT | Template documents |

The value must be one the type coerces, or the merge is refused (`check` reports `constant-value-type`): an INTEGER a whole number, a BOOLEAN `true`/`false` or `1`/`0`, and a temporal value **quoted** in the site's form — DATE `"2026-03-20"`, DATETIME `"2026-03-20 14:30:00"` (a space, not ISO's `T`), TIME `"14:30:00"`. Unquoted, YAML reads a date as a timestamp and the merge sends it in a form the site refuses. `multiple: true` needs a YAML list and `multiple: false` one value; a file that leaves `multiple` out keeps what the constant already is.

### Naming
- `PREFIX_DESCRIPTIVE_NAME` in UPPER_SNAKE_CASE
- Examples: `CM_ADMIN_GROUP`, `CM_STATUS_OPEN_ID`, `CM_MAX_ATTACHMENTS`

### Common Use Cases

**Group references** — store group IDs so security expressions are readable (see `security-patterns.md` "Group Constants"):
```
cons!CM_ADMIN_GROUP
cons!CM_CASE_MANAGER_GROUP
```

**Reference-table ids** — a status or other managed value lives in a reference table (see `data-modeling.md` "Status and Other Managed Value Sets"); an INTEGER constant holds the id of a row the logic depends on, so expressions don't hardcode the number:
```
cons!CM_STATUS_OPEN_ID      /* INTEGER: id of the Open row */
cons!CM_STATUS_CLOSED_ID
```

**Configuration** — values that may change:
```
cons!CM_MAX_ATTACHMENTS     /* INTEGER: 10 */
cons!CM_DEFAULT_SLA_DAYS    /* INTEGER: 5 */
```

---

## Groups

The auto-generated PREFIX Administrators and PREFIX Users groups, when to add role groups, the hierarchy and the matching GROUP constants are in `security-patterns.md` "Group Hierarchy". This section is the group's file.

### A Group's File

`groups/CM_Case_Managers.yaml`:

```yaml
description: Case managers for the CM application
name: CM Case Managers
parentGroupUuid: _e-0000e5bd-0e0e-8000-4d53-01075c01075c_101
```

- `name` — `PREFIX RoleName` in Title Case (e.g., `CM Case Managers`). Group names are **global**, not scoped to the application, so a name already taken elsewhere in the environment is refused with `Group already exists with name: <name>`
- `parentGroupUuid` (optional) — the **uuid** of PREFIX Users, to nest under it for inherited base access. `appian-dev uuid "PREFIX Users"` prints it — the group's file holds none; a name here is refused. **Create-time only:** it is not returned on read, so it disappears from the file after the first merge, and adding it to an existing group's file does nothing. See `security-patterns.md` for reparenting
- `description` (optional)
- `members` is always null here — membership is runtime data, held in the branch's `data/<scenario>/data.sqlite` store (`group_member_user`, `group_member_group`), filled by `checkout_branch runtimeData=true` and written back by `push_data`. See `security-patterns.md`

---

## Folders

### Folder Types

Every folder file in `folders/` carries a `folderType`, and it is what decides which objects
may name that folder as their `parentFolderUuid`. The server enforces it rather than ignoring
it — a rule pointed at a document folder is refused with `Parent folder is not a Rules and
Constants folder: <uuid>`, and one pointed at a process-model folder with `Parent folder not
found` (the content engine does not hold that uuid at all). Never pick a folder by its name — a
designer can rename any of them — and never guess: read `folderType` out of the file, and the folder's uuid from
`appian-dev uuid folders/<file>.yaml`.

| `folderType` | What goes in it |
|---|---|
| `RULES_FOLDER` | Expression rules, interfaces and constants. The parent for anything expression-shaped. |
| `KNOWLEDGE_CENTER` | The root of a document tree. Holds `DOCUMENT_FOLDER` sub-folders — **not documents**. Appian Designer puts a document only in a document folder, and a document whose parent is a Knowledge Center is refused: make a `DOCUMENT_FOLDER` in it and use that. |
| `DOCUMENT_FOLDER` | A document sub-folder inside a Knowledge Center. Documents only. Named `KNOWLEDGE_FOLDER` in branches downloaded before the plugin renamed it; read both, write the new one. |
| `PROCESS_MODEL_FOLDER` | Process models only, and the only place one can live. |

A `PROCESS_MODEL_FOLDER` is not a content object — it belongs to the process engine — which is
why it has no version history, why its security roles are a process model's rather than a
content object's, and why it is listed under its own `PROCESS_MODEL_FOLDER` object type instead
of `FOLDER`. Nothing about how you use it changes; the file is the same shape as the other three.

### Application Defaults

App creation auto-generates one of each: a `RULES_FOLDER`, a `KNOWLEDGE_CENTER`, and a
`PROCESS_MODEL_FOLDER`. List `folders/` to see them — each has a `folderType` and a
`parentFolderUuid`. `new_object` picks the right one for the kind you are creating — the rules
folder for a rule, interface, constant, integration or decision, the process-model folder for a
process model — so you normally do not name a folder at all. **A document is the exception:**
which document folder it goes in is yours to say, so `appian-dev new document` without `-folder`
is refused and lists the branch's document folders.

### When to Create Additional Folders
- Sub-folders under Knowledge Center (Templates, Reports, Attachments)
- Sub-folders under rules folder for large applications

A folder's type is its parent's — the site infers it, and refuses a stated `folderType` its parent
contradicts — and `appian-dev new folder` writes it into the file, because `check` judges what may
go in a folder by the type its file states. `-type` picks one and, without `-folder`, the parent
the application keeps it in:

```
appian-dev new -type DOCUMENT_FOLDER folder "ACME Templates"     # in the Knowledge Center
appian-dev new -folder <rules-folder-uuid> folder "ACME Helpers"   # a RULES_FOLDER
```

Only `DOCUMENT_FOLDER`, `RULES_FOLDER` and `PROCESS_MODEL_FOLDER` can be created; a Knowledge Center
is made in the designer. `check` refuses a new folder that states no `folderType` (`folder-type`).

Every folder requires `parentFolderUuid` — no top-level creation without a parent. On an existing folder, only `name` and `description` can be changed.

**A merge cannot move an object that exists** — a folder, rule, interface, constant, integration, decision, process model or document. No update reads `parentFolderUuid` (every create takes it, no update does), so `check` refuses an edit to it (`read-only-field` on a folder, `create-only-field` on the rest). To move one, move it in the Appian designer, then `appian-dev rebase` to bring the moved copy into the branch. Recreating it in the other folder and deleting the old one is not the same thing: the new object has a new uuid, and everything that referenced the old one would have to follow it.

---

## Documents

**A document's file is metadata only.** The bytes are beside it: a checkout writes every application document's bytes to `document-content/<entry>`, and `document-content/_manifest.json` says which entry is which document's uuid. So a diff of `documents/report.pdf.yaml` says nothing about the content; `status` does, since it reports a document whose `document-content/` file changed as modified. A document a *process* generated is not an application member, and no checkout fetches it.

### Upload Requirements
- `name` — include extension (e.g., `report.pdf`, max 255 chars); the extension is derived from the last dot
- `parentFolderUuid` — must be a document folder *inside* a knowledge center, never the knowledge center itself: the site refuses a document whose parent is a knowledge center ("is a Knowledge Center, and a document goes in a document folder inside one"), a community, or a process model folder ("Parent folder not found"), as Appian Designer only ever places a document in a document folder. It takes a rules folder, but that is no place for a document, and `check` refuses that as well as the rest (`wrong-kind`). `appian-dev new document` needs `-folder` naming the document folder
- `fileContent` — base64 of the bytes, at creation only. Any bytes: a `.docx`, a `.pdf` or an image goes in the same way as text (`base64 < template.docx`). `new_object` seeds a single newline, so a new document is a valid empty text file until you replace it

### What a Merge Accepts
From the document's file, only `name` and `description`. `extension`, `size`, `createdAt` and `parentFolderUuid` are reported by the server; editing one is reported back rather than applied. The file holds no `modifiedAt`: the site moves it whenever anything in the folder changes, so the branch keeps it beside the file rather than in it, and `fmt` takes one out of a file an older checkout wrote. A folder's file holds none either.

**To replace a checked out document's bytes, overwrite its `document-content/` file** and merge. The merge uploads the file as the document's next version, keeping its uuid, name and extension, and says so in its result ("replaced the document's bytes with document-content/…"). An emptied file is refused, since the site keeps no empty document. A branch checked out before the checkout recorded each file's digest sees only a change of size, so check such a branch out again before editing bytes in place. A new document's bytes go in `fileContent` instead.

### Reading What Is Inside a Document

**Out of the box, an expression cannot read a document's contents.** No Appian function returns the
text of an uploaded file, and a process has no built-in node that parses one; Appian's own document
AI (Extract From Document) is for PDFs and forms, not for data files. Do not build a workaround that
posts the document to the site's own Web API — it needs a service account an agent cannot create.

**Common App Market plugins do it, and many sites have them.** Look before deciding a requirement is
impossible — the branch lists what its site offers:

```bash
appian-dev functions -search excel; appian-dev functions -search csv; appian-dev functions -search pdf
grep -iE 'excel|csv' .devmcp/node-types.txt
```

Those two lists are the site's whole vocabulary, so an empty answer is final: decide then, rather than
searching other functions for one that might read a file.

| Plugin | Gives you |
|---|---|
| Excel Tools | `readexcelsheet`, `readexcelsheetpaging`, `readexcelbyheaders`, `excelreadcellsbyname` / `bynumber`, `previewcsvforimport`, `validatedocumentheaders`; smart services Import CSV to Database, Import Excel to Database, Convert Excel to CSV |
| Text File Utilities | `readtextfromfile` — a text or CSV file's contents as text |
| PDF Tools | `getpdftext`, `findpageswithtext`, `getpdffields` |
| JSON Tools | `fromjsondocumenttocustommap` and other JSON-document readers |

A plugin function's parameters are in `appian-dev functions -v <name>` with the rest. **The local runtime
implements some plugin functions and not others** — the common ones met in real applications, with
more being added. Each function's `appian-dev functions` line says which, for the appian-dev you are
running ("runs locally" or "not run locally"). Answer one it does not run in the world's `function-mocks.yaml` (see
`local-testing.md`) to run the rule locally, and test the real one on the site.

When the site has none of these, say so in the result and fall back to something a user can do in
the interface — paste the file's contents into a paragraph field, for example — rather than
dropping the requirement silently.

### Naming
- Include file extension: `case-template.xlsx`, `welcome-email.html`
- For templates: `PREFIX Template Name.ext`

---

## Translation Sets

A merge writes a translation set whole, and the site refuses the whole set over any one string. `check` reports each refusal as `translation-set-value`:

- `defaultLocale` must be one of `enabledLocales`.
- Every string needs a non-blank value in the default locale, and may hold values only in enabled locales.
- A string's `variables` are derived from the `{name}` placeholders in its default-locale text. Leave the key out of a new string; if you keep it, it must list exactly those names (`\{` is a literal brace, not a placeholder).

---

## Dependency Position

Groups, folders and constants come right after the application, and documents last (`change-planning.md` "Dependency Ordering"). Groups, folders, and constants must exist before objects that reference them — on the site, or as drafts in the same merge.
