"""Tool profiles — which of this server's tools are exposed, and why.

DevMCP has two shapes now. The original one is this server talking to the plugin's
servlets: every design object is created, read and written through a tool call. The
newer one is DevMCP Local, a Go server that downloads an application to YAML files so
an agent can search and edit them with its own filesystem tools, then saves them back
(``download_project`` / ``new_object`` / ``save_project`` / ``diff`` /
``revert_object``), and mirrors a project's runtime data back with ``push_data``.

When DevMCP Local is present, most of the tools here become a second way to do what it
already does — and two ways to update an interface is worse than one, because the agent
has to choose. The ``local`` profile hides them. What stays is what DevMCP Local cannot
do, which is a shorter and more interesting list than it sounds:

  1. State a project file cannot hold — document bytes, object security, record events,
     record-view order, a portal's published state.
  2. Reading data rows, which a project holds but only for the application it was
     downloaded from.
  3. Test cases, which a download carries by default but can be told to skip — leaving a
     project whose files cannot show whether an object has cases or merely lacks them.
  4. Object kinds it never downloads (AI skills, AI agents, robotic tasks).
  5. Authoring schemas: the enumerations an agent needs before it can hand-write a
     process-model node or a connected system.
  6. Application scope — membership is not a downloadable kind, and finding an
     application to connect a project to happens before any project exists.
  7. Questions only the remote can answer authoritatively (dependents, version history).

Execution used to be on that list and is not any more. `appian-dev test` runs an object's
stored cases, or one ad-hoc evaluation with given inputs, and `-on local|remote|both`
chooses the runtime — so the seven run/test tools became a second spelling of one verb,
and the flag is the version that can also compare the two runtimes case by case. One verb
with a flag is less to hold than seven tools, which is the whole point of the profile.

Writing runtime data used to be on the list too. A project's data file now holds rows and
group memberships, `push_data` mirrors them onto a server, and `diff` reports how they
differ — so the three row writes and the three membership tools became a second spelling of
a verb the project already has, and the tool version is the one that cannot be diffed,
dry-run or made to agree with the file it bypassed.

No delete tool survives at all now. Removing a file deletes the object on the next save, so
all thirteen design-object deletes were already hidden; `deleteRecordData` and
`removeGroupMember` were the last two, and they were deleting runtime data a push deletes
by making the server match the file.

Profiles are selected by ``LCP_TOOL_PROFILE`` and default to ``full``, so an install
without DevMCP Local sees exactly the surface it saw before.
"""

from __future__ import annotations

import logging
import os

logger = logging.getLogger(__name__)

FULL = "full"
LOCAL = "local"
PROFILES = (FULL, LOCAL)

ENV_VAR = "LCP_TOOL_PROFILE"


# ── The local-mode allowlist ──────────────────────────────────────────────────
# Grouped by the reason each entry survives, because the reason is what a future
# reader needs: when DevMCP Local grows the ability, the group is what gets deleted.
#
# An allowlist rather than a denylist, deliberately — a tool added to this server later
# is hidden in local mode until someone decides it belongs, instead of appearing in the
# agent's list unreviewed.

# 1. State a project's YAML cannot hold.
#
# A document's bytes now travel ONE WAY. A download fetches them (POST /documents/content/zip,
# in chunks) and writes them to document-content/ beside the project, so reading a document
# locally is no longer a gap — but nothing local sends bytes back, and the document's own YAML
# file is metadata only, taking `name` and `description` on a PUT and nothing else. These two
# tools are the write half, which is why the pair survives while the read half no longer needs
# to. Security has no local representation. Record events are not among the record-type file's
# sections (fields/relationships/views/actions/user-filters), so they are unreachable from it.
# View *order* is preserved on read but never re-applied on save, so a reordering in the
# file is silently not performed — the reorder endpoint is the only way to do it.
#
# A portal's `publish` is the same shape of gap, arrived at from the other direction: it
# is DROPPED on read, because the server changes it with nobody writing (a portal
# republishes itself), so a file carrying it would turn every later save into a refusal.
# Publishing is therefore not something a project file can express, and these two tools
# are the only way to do it without opening Designer.
_UNREPRESENTABLE_STATE = frozenset({
    "uploadDocument",
    "replaceDocumentContent",
    "getObjectSecurity",
    "updateObjectSecurity",
    "configureRecordEvents",
    "getRecordEventsConfig",
    "reorderRecordTypeViews",
    "publishPortal",
    "unpublishPortal",
})

# 2. Record data, READ ONLY — and the read survives on a narrower reason than it used to.
#
# The writes went to `push_data`, which mirrors a project's data file onto a server: only-local
# rows are inserted, differing rows updated, server-only rows DELETED, and `diff` reports the
# same delta first. That is strictly more than the three write tools could do, because a tool
# call wrote rows nothing local knew about — the next render disagreed with the site for a
# reason no diff could name.
#
# `listRecordData` stays because it takes a record type uuid and nothing else. The local row
# fetch is project-scoped (POST /api/projects/{name}/data/rows), so reading a table on a site
# with no project registered — an unfamiliar site, or one being surveyed before a project
# exists — has no other spelling.
_RECORD_DATA_READ = frozenset({
    "listRecordData",
})

# Group membership was part of group 1 and is retired whole — listGroupMembers, addGroupMembers
# and removeGroupMember. `members` being null in the group's YAML file was the stated reason the
# trio survived, and it is still null; what changed is that membership is not held in the YAML
# at all. It is held in the project's data file, which the download fills for every group the
# project carries and `push_data` mirrors back, member by member, adds and removals both.
#
# The read went with the writes rather than surviving the way listRecordData did, even though
# the same "a site with no project registered" gap applies to it. That is the user's decision
# that membership is runtime data the project owns end to end, and it is one line to reverse if
# a projectless membership read turns out to be missed.

# 3. Test cases, READS ONLY. Writing one is a file edit now: a case round-trips through the
# object's own YAML — a save writes an edited, added or removed case back, a nameless case
# included — and `download_project` asks for test cases by default, so the ordinary project
# has something local to edit.
#
# The nameless case was the last thing keeping the write half. A name is OPTIONAL in Appian
# (367 of 3321 stored cases across nine real applications have none, and in 365 of those it is
# the object's only case), the file used to identify a case by name alone, so a nameless one
# could be read and not written. It is identified by its POSITION among the object's other
# nameless cases now; devmcp-local writes at that position and the plugin accepts an
# explicitly empty `name` where it used to 400. Verified live against the deployed JAR on
# 2026-09-06: test_case_nameless 30 checks and test_case_write_back 48 checks, all passing.
#
# The reads survive because one state still has no local list at all: a project downloaded
# with testCases=false, or from a deployment with the feature turned off. There, a save
# deliberately leaves the section alone rather than re-creating it (see saveTestCases), so an
# agent that cannot see the remote's cases cannot tell an object with none from an object whose
# cases were not downloaded — and those read the same in the file. Re-downloading is the fix
# for the first; nothing fixes the second, so the reads stay.
#
# The writes do NOT survive that state. A remote-only write in a project whose files cannot
# hold the result is precisely the drift this profile exists to prevent: the next save would
# not see it, and the next download would silently replace it.
_TEST_CASES = frozenset({
    "listExpressionRuleTestCases",
    "getExpressionRuleTestCase",
    "listInterfaceTestCases",
    "getInterfaceTestCase",
})

# Execution was group 4 and is retired: runExpressionRuleTestCase, runAllExpressionRuleTestCases,
# runInterfaceTestCase, runAllInterfaceTestCases, testRule, testInterface and testProcessModel are all
# hidden in local mode now. `appian-dev test` covers every one of them — `-on remote` proxies to the
# same plugin routes through the DevMCP Local server, which is where the session already lives, and
# `-eval -input name=value` is the ad-hoc run the three test* tools were.
#
# Nothing was traded away for the smaller surface. The reverse: `-on remote` reaches an object whose
# cases were never downloaded (a project synced with testCases off has no local cases at all), `-on
# both` runs each case twice and reports it once at the worse verdict, and a run that names no runtime
# stays offline, so the cheap answer is the default rather than the one an agent has to know to ask for.
#
# The one thing this loses is a tool call that ran a case by UUID and nothing else. `-case` takes a
# uuid, so it does not lose that either.

# 4. Object kinds DevMCP Local never downloads, so there is no local file to read or edit
# instead. Reads, plus the one write any of them has: updateAiSkill survives for the reason
# the tempo report writes below do — a remote-only write is drift when a project file holds
# the same state, and nothing local holds an AI skill at all. It is also the only way to
# change one outside the designer, since no route creates or deletes a skill.
_UNDOWNLOADED_KINDS = frozenset({
    "listAiSkills",
    "getAiSkill",
    "updateAiSkill",
    "listAgents",
    "getAgent",
    "listRoboticTasks",
    "getRoboticTask",
})

# 4b. Tempo reports, which DevMCP Local does not download either — but unlike the kinds
# above, one is REACHED from something a project does hold. A site page of type
# TEMPO_REPORT names a report in its `targetUuid`, and several downloaded applications
# have such pages, so an agent editing a site file locally has a uuid it cannot resolve
# and no way to make a new report to point at.
#
# So the writes survive here where the test-case and record-data writes did not. Their
# reason for going was drift: the project file held the same state, so a remote-only
# write was a change the next save could not see and the next download would replace.
# Nothing local holds a tempo report at all, so there is no file to disagree with.
#
# The delete is still absent, like every other delete in this profile.
#
# This whole group is what gets deleted when devmcp-local learns to download tempo
# reports — at which point the site page target resolves locally and `save_project`
# writes the report back like any other object.
_TEMPO_REPORTS = frozenset({
    "listTempoReports",
    "getTempoReport",
    "createTempoReport",
    "updateTempoReport",
})

# 5. Authoring schemas — the "what shape does this field take" oracles. `new_object`
# writes a skeleton, but nothing local enumerates the node types a process model may
# contain or the fields a connected system type expects. listProcessModelFolders is here
# for the same reason: process models live in PM folders, which are not content folders
# and are not enumerated locally, and `new_object` takes a parentFolderUuid.
_AUTHORING_SCHEMAS = frozenset({
    "listProcessModelNodeTypes",
    "getProcessModelNodeTypeSchema",
    "listConnectedSystemTypes",
    "getConnectedSystemType",
    "listProcessModelFolders",
})

# 6. Application scope and bootstrap. An application's object membership is not a
# downloadable kind, and nothing in the local tool set tells an agent which application
# uuid to connect a project to in the first place. (DevMCP Local's HTTP API does have
# routes for listing and creating applications — they are just not exposed as tools, so
# these stay until they are.)
#
# deleteApplication is deliberately NOT here: nothing in the local workflow needs it and
# it is the most destructive tool in the set.
_APPLICATION_SCOPE = frozenset({
    "listApplications",
    "getApplication",
    "createApplication",
    "addObjectsToApplication",
    "updateApplication",
    "listApplicationObjects",
})

# 7. Questions the remote answers better. getObjectDependents is the authoritative
# dependency answer — the local reference scan is a text scan and misses derived edges.
# Version history and folder placement have local HTTP routes but no local tools.
# getDevMcpVersionInfo also reports the active profile, so a session confused about a
# missing tool has a way to find out which surface it is talking to.
_REMOTE_AUTHORITATIVE = frozenset({
    "listObjectVersions",
    "getObjectDependents",
    "listFolders",
    "listFolderContents",
    "getDevMcpVersionInfo",
})

# There is deliberately no delete group. Removing an object's YAML file deletes it on the
# next `save_project` — which names what it would delete and makes the caller repeat the
# uuids — so every delete tool over a downloadable kind is hidden, including
# deleteRecordType. That last one was held back for a while over an unmeasured question:
# whether DELETE /record-types/{uuid} drops the underlying table. It does not (the plugin
# factory's `record_type_delete_table` suite seeds a row, deletes the record type, and
# reads the row back through a new one over the same table), so a record type deletes
# locally like anything else and the local delete says which table it left behind.
#
# deleteApplication is absent for the reason it always was: nothing in the local workflow
# needs it. An application is also not file-deletable — removing the application file
# deletes nothing, because the file describes a container whose absence would take every
# member with it.
#
# No delete of any kind remains. The last two were not design objects at all — deleteRecordData
# and removeGroupMember — and they went when `push_data` made a server's runtime data match the
# project's file, which is deleting a row or a member by stating the file it should agree with
# rather than by naming the thing to destroy.

# The groups above, each behind the phrase that describes it to an agent. This is the only
# place the local surface is summarized in words, and the summary is DERIVED from the sets
# rather than written beside them: getDevMcpVersionInfo used to carry its own sentence, and
# when execution, group membership and deletion were retired from the profile the sets lost
# them while the sentence kept all three — so a tool whose job is to say where a capability
# went was naming three that had gone nowhere, because they no longer existed here at all.
#
# A label is a capability, not an enumeration: it says what an agent can still do here, and
# the group's own comment above says why. Retiring a group means deleting its entry, which
# removes it from the message in the same edit.
LOCAL_MODE_GROUPS: dict[str, frozenset[str]] = {
    "document bytes, object security, record event configuration, record-view order "
    "and portal publishing": _UNREPRESENTABLE_STATE,
    "reading record data on a site with no project registered": _RECORD_DATA_READ,
    "reading an object's stored test cases": _TEST_CASES,
    "AI skills, AI agents and robotic tasks": _UNDOWNLOADED_KINDS,
    "tempo reports": _TEMPO_REPORTS,
    "process-model node and connected-system authoring schemas": _AUTHORING_SCHEMAS,
    # Not "application membership": group membership was retired from this profile, and a
    # bare "membership" in the one sentence describing what is left reads as that.
    "listing and creating applications, and which objects they contain": _APPLICATION_SCOPE,
    "version history, dependents and folder placement": _REMOTE_AUTHORITATIVE,
}

LOCAL_MODE_TOOLS: frozenset[str] = frozenset().union(*LOCAL_MODE_GROUPS.values())


def local_mode_summary() -> str:
    """The local surface named as capabilities, for a message an agent reads."""
    labels = list(LOCAL_MODE_GROUPS)
    return "; ".join(labels[:-1]) + "; and " + labels[-1]

PROFILE_TOOLS: dict[str, frozenset[str] | None] = {
    # None means "every registered tool" — the full profile adds no transform at all,
    # so an install without DevMCP Local behaves exactly as it did before profiles.
    FULL: None,
    LOCAL: LOCAL_MODE_TOOLS,
}


def resolve_profile() -> str:
    """Read the active profile from the environment, defaulting to ``full``.

    Raises ValueError on an unrecognized value rather than falling back. A typo'd
    profile name silently serving the full tool surface is the failure this guards: the
    operator asked for a reduced surface and would have no way to tell they did not get
    one.
    """
    raw = os.environ.get(ENV_VAR, FULL).strip().lower()
    if raw not in PROFILES:
        raise ValueError(
            f"{ENV_VAR}={raw!r} is not a known tool profile. "
            f"Valid values: {', '.join(PROFILES)}."
        )
    return raw


def apply_tool_profile(mcp, profile: str) -> None:
    """Hide every tool the profile does not name.

    Disabling is done with FastMCP's visibility transforms, which drop a tool from
    ``tools/list`` *and* make calling it an unknown-tool error. That matters more than it
    looks: a client that cached the tool list would otherwise still succeed at a write
    this profile exists to route through DevMCP Local instead.

    Implemented as disable-all-then-re-enable rather than ``mcp.enable(only=True)``,
    because ``only=True`` disables every component *type* — a resource or prompt added
    to this server later would vanish with no mention of tools anywhere.

    Names in the allowlist that match no registered tool are silently inert here; that
    drift is caught at commit time by ``test_tool_profiles.py``, which checks the
    allowlist against the full profile's actual tool names.
    """
    allowed = PROFILE_TOOLS[profile]
    if allowed is None:
        return
    # Order is load-bearing: later transforms override earlier ones.
    mcp.disable(components={"tool"})
    mcp.enable(names=set(allowed), components={"tool"})
    logger.info(
        "Tool profile %r applied: %d tools exposed, the rest hidden "
        "(DevMCP Local owns them).",
        profile,
        len(allowed),
    )
