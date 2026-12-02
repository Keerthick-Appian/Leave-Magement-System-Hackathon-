"""Objects domain MCP tools — cross-cutting operations on any design object."""

import asyncio
import datetime
from enum import Enum as _Enum
from http import HTTPStatus
from typing import Annotated

from fastmcp.exceptions import ToolError
from lcp_client.api.design_objects_ai_skills import list_ai_skills
from lcp_api_plugin_client.api.applications import (
    list_application_agents,
    list_application_constants,
    list_application_custom_data_types,
    list_application_data_stores,
    list_application_decisions,
    list_application_documents,
    list_application_expression_rules,
    list_application_folders,
    list_application_groups,
    list_application_interfaces,
    list_application_portals,
    list_application_process_models,
    list_application_processes,
    list_application_record_types,
    list_application_robotic_tasks,
    list_application_sites,
    list_application_translation_sets,
)
from lcp_api_plugin_client.api.connected_systems import (
    list_application_connected_systems,
)
from lcp_api_plugin_client.api.integrations import list_application_integrations
from lcp_api_plugin_client.api.objects import (
    get_object_dependents,
    get_object_security,
    list_object_versions,
    list_objects,
    update_object_security,
)
from lcp_api_plugin_client.types import UNSET
from lcp_api_plugin_client.api.web_ap_is import list_application_web_apis
from lcp_api_plugin_client.models.role_entry import RoleEntry
from lcp_api_plugin_client.models.security_update_request import SecurityUpdateRequest
from lcp_api_plugin_client.types import UNSET
from pydantic import Field


from . import _safe_to_dict, logger, tool_error, unwrap_response
from .ai_skills import _unwrap_lcp_response
from .models import RoleAssignment
from mcp.types import ToolAnnotations


class ObjectType(str, _Enum):
    """Valid object types for filtering listApplicationObjects."""

    RECORD_TYPES = "recordTypes"
    INTERFACES = "interfaces"
    EXPRESSION_RULES = "expressionRules"
    PROCESS_MODELS = "processModels"
    PROCESSES = "processes"
    SITES = "sites"
    PORTALS = "portals"
    GROUPS = "groups"
    CONSTANTS = "constants"
    CONNECTED_SYSTEMS = "connectedSystems"
    INTEGRATIONS = "integrations"
    WEB_APIS = "webApis"
    DOCUMENTS = "documents"
    FOLDERS = "folders"
    AGENTS = "agents"
    AI_SKILLS = "aiSkills"
    ROBOTIC_TASKS = "roboticTasks"
    CUSTOM_DATA_TYPES = "customDataTypes"
    DATA_STORES = "dataStores"
    DECISIONS = "decisions"
    TRANSLATION_SETS = "translationSets"


# Max items included inline per object type. Types with more than this are
# summarized with a count + referral to the object-specific list tool instead
# of returning every item, keeping the response small enough for agent context.
_INLINE_LIMIT = 100

# We fetch one extra item so overflow can be detected from the page size alone,
# independently of the server-reported `total`. If a future endpoint ever drops
# `total`, this ensures we still recognize (and flag) a truncated type rather
# than silently returning a capped page as if it were complete.
_FETCH_LIMIT = _INLINE_LIMIT + 1

# Object type key -> the dedicated list tool that supports full limit/offset
# paging. Used to refer callers to complete results when a type is truncated.
# "processes" has no dedicated paging tool (endpoint is not implemented).
_LIST_TOOL_BY_KEY = {
    "recordTypes": "listRecordTypes",
    "interfaces": "listInterfaces",
    "expressionRules": "listExpressionRules",
    "processModels": "listProcessModels",
    "sites": "listSites",
    "portals": "listPortals",
    "groups": "listGroups",
    "constants": "listConstants",
    "connectedSystems": "listConnectedSystems",
    "integrations": "listIntegrations",
    "webApis": "listWebApis",
    "documents": "listDocuments",
    "folders": "listFolders",
    "agents": "listAgents",
    "aiSkills": "listAiSkills",
    "roboticTasks": "listRoboticTasks",
    "customDataTypes": "listApplicationCustomDataTypes",
    "dataStores": "listApplicationDataStores",
    "decisions": "listDecisions",
    "translationSets": "listTranslationSets",
}


def _parse_iso_date(value: str | None, param_name: str):
    """Parse an ISO date (yyyy-MM-dd) to a date, or UNSET when absent.

    Raises ToolError on a malformed value so the caller gets an actionable message rather than
    an opaque server-side error.
    """
    if not value:
        return UNSET
    try:
        return datetime.date.fromisoformat(value.strip())
    except ValueError as e:
        raise ToolError(f"Invalid {param_name}: '{value}'. Expected an ISO date (yyyy-MM-dd).") from e


def register_tools(mcp, client, lcp_client=None):
    @mcp.tool(
        meta={"object_type": "Application", "action_type": "GET"},
        annotations=ToolAnnotations(
            title="List Application Objects",
            readOnlyHint=True,
            destructiveHint=False,
            idempotentHint=True,
            openWorldHint=False,
        ),
    )
    async def listApplicationObjects(
        appUuid: str,
        objectTypes: Annotated[
            list[ObjectType] | None,
            Field(description="Filter to specific object types. Omit or pass empty list to return all types."),
        ] = None,
    ) -> dict:
        """List design objects in an application. Use this for broad discovery instead of calling individual list tools. Optionally filter to specific object types to reduce response size.

        Returns a dict keyed by object type. Each value has a `total` count and
        either an `items` array (when the count is small) or, when a type has
        more than 100 objects, a `truncated` flag and a `message` referring you
        to the object-specific list tool (e.g. listInterfaces) which supports
        full limit/offset paging. This keeps the response compact while never
        silently dropping objects — the true count is always reported.
        """

        def _summarize(key, result):
            """Build the per-type entry: full items if small, else a count + referral."""
            items = result.get("items", []) or []
            total = result.get("total")

            # We requested _FETCH_LIMIT (_INLINE_LIMIT + 1) items, so a full page
            # of that size means there are more than _INLINE_LIMIT — overflow we
            # can detect without trusting `total`. If the endpoint dropped `total`
            # entirely, warn (this path is the one that could silently truncate)
            # and fall back to the page-size signal.
            overflow_from_page = len(items) > _INLINE_LIMIT
            if total is None:
                logger.warning(
                    "listApplicationObjects: '%s' response omitted 'total'; "
                    "using page-size overflow to detect truncation.",
                    key,
                )
                truncated = overflow_from_page
            else:
                truncated = total > _INLINE_LIMIT

            if truncated:
                entry = {"truncated": True}
                if total is not None:
                    entry["total"] = total
                    count_phrase = f"{total} {key}"
                else:
                    count_phrase = f"More than {_INLINE_LIMIT} {key}"
                list_tool = _LIST_TOOL_BY_KEY.get(key)
                if list_tool:
                    entry["message"] = (
                        f"{count_phrase} exceed the inline limit of {_INLINE_LIMIT}. "
                        f"Use {list_tool}(appUuid=...) with limit/offset to page through all of them."
                    )
                else:
                    entry["message"] = (
                        f"{count_phrase} exceed the inline limit of {_INLINE_LIMIT}; "
                        f"no dedicated paging tool is available for this type."
                    )
                return key, entry

            # Not truncated: drop the extra probe item if the endpoint returned it.
            return key, {
                "total": total if total is not None else len(items),
                "items": items[:_INLINE_LIMIT],
            }

        async def _list(coro, key):
            try:
                resp = await coro
                result = _safe_to_dict(unwrap_response(resp))
                return _summarize(key, result)
            except Exception:
                return key, {"total": 0, "items": []}

        async def _list_lcp(coro, key):
            try:
                resp = await coro
                result = _safe_to_dict(_unwrap_lcp_response(resp))
                return _summarize(key, result)
            except Exception:
                return key, {"total": 0, "items": []}

        all_fetchers = {
            "recordTypes": lambda: list_application_record_types.asyncio_detailed(
                app_uuid=appUuid, client=client, limit=_FETCH_LIMIT, offset=0
            ),
            "interfaces": lambda: list_application_interfaces.asyncio_detailed(
                app_uuid=appUuid, client=client, limit=_FETCH_LIMIT, offset=0
            ),
            "expressionRules": lambda: list_application_expression_rules.asyncio_detailed(
                app_uuid=appUuid, client=client, limit=_FETCH_LIMIT, offset=0
            ),
            "processModels": lambda: list_application_process_models.asyncio_detailed(
                app_uuid=appUuid, client=client, limit=_FETCH_LIMIT, offset=0
            ),
            "sites": lambda: list_application_sites.asyncio_detailed(
                app_uuid=appUuid, client=client, limit=_FETCH_LIMIT, offset=0
            ),
            "portals": lambda: list_application_portals.asyncio_detailed(
                app_uuid=appUuid, client=client, limit=_FETCH_LIMIT, offset=0
            ),
            "groups": lambda: list_application_groups.asyncio_detailed(
                app_uuid=appUuid, client=client, limit=_FETCH_LIMIT, offset=0
            ),
            "constants": lambda: list_application_constants.asyncio_detailed(
                app_uuid=appUuid, client=client, limit=_FETCH_LIMIT, offset=0
            ),
            "connectedSystems": lambda: list_application_connected_systems.asyncio_detailed(
                app_uuid=appUuid, client=client, limit=_FETCH_LIMIT, offset=0
            ),
            "integrations": lambda: list_application_integrations.asyncio_detailed(
                app_uuid=appUuid, client=client, limit=_FETCH_LIMIT, offset=0
            ),
            "webApis": lambda: list_application_web_apis.asyncio_detailed(
                app_uuid=appUuid, client=client, limit=_FETCH_LIMIT, offset=0
            ),
            "documents": lambda: list_application_documents.asyncio_detailed(
                app_uuid=appUuid, client=client, limit=_FETCH_LIMIT, offset=0
            ),
            "folders": lambda: list_application_folders.asyncio_detailed(
                app_uuid=appUuid, client=client, limit=_FETCH_LIMIT, offset=0
            ),
            "agents": lambda: list_application_agents.asyncio_detailed(
                app_uuid=appUuid, client=client, limit=_FETCH_LIMIT, offset=0
            ),
            "aiSkills": lambda: list_ai_skills.asyncio_detailed(
                client=lcp_client,
                limit=_FETCH_LIMIT,
                offset=0,
                x_appian_api_version="beta",
            ),
            "roboticTasks": lambda: list_application_robotic_tasks.asyncio_detailed(
                app_uuid=appUuid, client=client, limit=_FETCH_LIMIT, offset=0
            ),
            "translationSets": lambda: list_application_translation_sets.asyncio_detailed(
                app_uuid=appUuid, client=client, limit=_FETCH_LIMIT, offset=0
            ),
            "processes": lambda: list_application_processes.asyncio_detailed(
                app_uuid=appUuid, client=client, limit=_FETCH_LIMIT, offset=0
            ),
            "customDataTypes": lambda: list_application_custom_data_types.asyncio_detailed(
                app_uuid=appUuid, client=client, limit=_FETCH_LIMIT, offset=0
            ),
            "dataStores": lambda: list_application_data_stores.asyncio_detailed(
                app_uuid=appUuid, client=client, limit=_FETCH_LIMIT, offset=0
            ),
            "decisions": lambda: list_application_decisions.asyncio_detailed(
                app_uuid=appUuid, client=client, limit=_FETCH_LIMIT, offset=0
            ),
        }

        if objectTypes:
            keys = {t.value for t in objectTypes}
        else:
            keys = set(all_fetchers.keys())

        _lcp_keys = {"aiSkills"}
        results = await asyncio.gather(
            *[_list_lcp(all_fetchers[k](), k) if k in _lcp_keys else _list(all_fetchers[k](), k) for k in keys]
        )
        return {key: entry for key, entry in results}

    @mcp.tool(
        meta={"object_type": "Object", "action_type": "GET"},
        annotations=ToolAnnotations(
            title="List Objects",
            readOnlyHint=True,
            destructiveHint=False,
            idempotentHint=True,
            openWorldHint=False,
        ),
    )
    async def listObjects(
        types: Annotated[
            list[str] | None,
            Field(
                description=(
                    "Object type names to include, e.g. ['RECORD_TYPE', 'INTERFACE']. "
                    "Case-insensitive; spaces or underscores accepted. Omit for all types. "
                    "Valid: AI_AGENT, AI_SKILL, BUSINESS_PROCESS, CONNECTED_SYSTEM, CONSTANT, "
                    "DASHBOARD, DATA_STORE, DATA_TYPE, DECISION, DOCUMENT, EXPRESSION_RULE, FEED, "
                    "FOLDER, GROUP, GROUP_TYPE, INTEGRATION, INTERFACE, PORTAL, PROCESS_MODEL, PROCESS_REPORT, "
                    "QUERY_RULE, RECORD_TYPE, REPORT, ROBOTIC_TASK, SITE, TEMPO_REPORT, "
                    "TRANSLATION_SET, WEB_API."
                )
            ),
        ] = None,
        query: Annotated[
            str | None,
            Field(
                description=(
                    "Search by name or description, like the Designer search box. Whitespace-separated "
                    "tokens must all match (case-insensitive substring) against either the name or description."
                )
            ),
        ] = None,
        lastModifiedBy: Annotated[
            list[str] | None,
            Field(description="Usernames; matches objects last modified by any of them."),
        ] = None,
        lastModifiedFrom: Annotated[
            str | None,
            Field(description="Inclusive lower bound for last-modified date (ISO yyyy-MM-dd)."),
        ] = None,
        lastModifiedTo: Annotated[
            str | None,
            Field(description="Inclusive upper bound for last-modified date (ISO yyyy-MM-dd)."),
        ] = None,
        appUuid: Annotated[
            str | None,
            Field(description="Restrict to objects associated with this application UUID."),
        ] = None,
        limit: int = 25,
        offset: int = 0,
    ) -> dict:
        """List design objects across applications, mirroring the Appian Designer "All Objects" view.

        Filters by object type, last-modified user, last-modified date range, a name/description
        search, and (optionally) a single application. Results are ordered most-recently-modified
        first (matching the Designer grid) and paged via limit/offset. Each item includes uuid,
        name, description, type, lastModifiedBy, and lastModifiedOn. This listing spans every type
        across every application, so the page size is capped at 50; requesting more returns 50.
        """
        try:
            types_param = ",".join(types) if types else UNSET
            modified_by_param = ",".join(lastModifiedBy) if lastModifiedBy else UNSET
            from_param = _parse_iso_date(lastModifiedFrom, "lastModifiedFrom")
            to_param = _parse_iso_date(lastModifiedTo, "lastModifiedTo")

            resp = await list_objects.asyncio_detailed(
                client=client,
                types=types_param,
                query=query or UNSET,
                last_modified_by=modified_by_param,
                last_modified_from=from_param,
                last_modified_to=to_param,
                app_uuid=appUuid or UNSET,
                limit=limit,
                offset=offset,
            )
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Security", "action_type": "GET"},
        annotations=ToolAnnotations(
            title="Get Object Security",
            readOnlyHint=True,
            destructiveHint=False,
            idempotentHint=True,
            openWorldHint=False,
        ),
    )
    async def getObjectSecurity(uuid: str) -> dict:
        """Get the security role map for any design object by UUID.

        Every role the object's type has is returned, assigned or not — an unassigned
        role arrives with empty groupUuids and userNames. A role that is absent means
        the type does not have it. Both groups and individual users are reported.

        Roles per type:
        - content (constants, expression rules, interfaces, decisions, integrations,
          connected systems, documents, folders) and applications: administrator,
          editor, viewer, deny_administrator, deny_editor, deny_viewer
        - process models: administrator, editor, manager, viewer, initiator,
          explicit_non_member
        - record types: administrator, editor, viewer, data_steward, prod_data_steward
        - sites, portals, web APIs: administrator, editor, viewer
        - groups: administrator

        For content-backed objects the response also includes:
        - inheritSecurity: whether the object inherits security from its parent
        - parentFolderUuid: UUID of the parent folder
        - inheritedGroupUuids / inheritedUserNames on each role: what the parent chain
          grants (read-only; ignored on update)

        Those three are null for non-content objects. A data type is refused: it has no
        security of its own, so read the applications containing it instead.
        """
        try:
            resp = await get_object_security.asyncio_detailed(uuid=uuid, client=client)
            status = resp.status_code.value if isinstance(resp.status_code, HTTPStatus) else int(resp.status_code)
            if status == 403:
                raise ToolError(f"Design object not found or not accessible: {uuid}")
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Security", "action_type": "UPDATE"},
        annotations=ToolAnnotations(
            title="Update Object Security",
            readOnlyHint=False,
            destructiveHint=True,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def updateObjectSecurity(
        uuid: str,
        roles: list[RoleAssignment],
        inheritSecurity: Annotated[
            bool | None,
            Field(
                description=(
                    "For content-backed objects (constants, expression rules, interfaces, "
                    "documents, folders), whether this object inherits security from its parent. "
                    "Omit to leave inheritance as it is. Ignored for non-content objects."
                )
            ),
        ] = None,
    ) -> dict:
        """Change the security role map for a design object by UUID.

        Only what you name changes. A role you do not list keeps its groups and its
        users — so granting one group 'viewer' cannot silently delete the deny roles or
        a process model's 'initiator'. Within a role you do list, omitting groupUuids or
        userNames leaves that side alone and passing [] clears it. Omitting
        inheritSecurity leaves inheritance as it is.

        Groups are named by uuid, not by name: Appian's own security read reports a
        display name a write will not accept. Call getObjectSecurity first — the valid
        role names differ per object type, and naming one the type does not have is
        refused. inheritedGroupUuids and inheritedUserNames are read-only and ignored
        here.

        A change that would remove your own administrator access is refused rather than
        applied, unless you are a system administrator. The response is a fresh read of
        the role map, so store that rather than assuming the request applied verbatim.
        """
        try:
            sdk_roles = [
                RoleEntry(
                    role_name=r.roleName,
                    # An omitted side leaves that side of the role as it is; [] clears it.
                    # The two must not collapse, so an unset field is dropped from the
                    # request rather than defaulted to an empty list.
                    group_uuids=UNSET if r.groupUuids is None else r.groupUuids,
                    user_names=UNSET if r.userNames is None else r.userNames,
                )
                for r in roles
            ]
            body = SecurityUpdateRequest(
                roles=sdk_roles,
                inherit_security=UNSET if inheritSecurity is None else inheritSecurity,
            )
            resp = await update_object_security.asyncio_detailed(uuid=uuid, client=client, body=body)
            status = resp.status_code.value if isinstance(resp.status_code, HTTPStatus) else int(resp.status_code)
            if status == 403:
                raise ToolError(f"Design object not found or not accessible: {uuid}")
            if status == 400:
                body_preview = resp.content.decode(errors="replace")[:500]
                raise ToolError(f"Invalid request: {body_preview}")
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Versions", "action_type": "GET"},
        annotations=ToolAnnotations(
            title="List Object Versions",
            readOnlyHint=True,
            destructiveHint=False,
            idempotentHint=True,
            openWorldHint=False,
        ),
    )
    async def listObjectVersions(
        uuid: str,
        limit: int = 50,
        offset: int = 0,
    ) -> dict:
        """List the version history of a design object by UUID.

        Use this for the occasional "show me the history" or "look at an older version"
        request — not for routine reads. Returns version metadata only (no object bodies),
        newest first.

        Results are paged: version chains are unbounded and a frequently-saved object can
        have tens of thousands of versions. `offset` counts back from the current version,
        so the default page is the 50 most recent. Compare `offset + len(versions)` against
        `total` to see whether older versions remain, and only page further back when you
        actually need them.

        The response includes:
        - uuid: the queried object's UUID
        - type: the resolved object type (e.g. EXPRESSION_RULE, INTERFACE, CONSTANT, RECORD_TYPE)
        - total: number of versions in the whole chain (not just this page)
        - limit / offset: the paging that was applied
        - versions: array of entries for this page, each with:
          - version: an opaque, object-type-specific version token
          - isCurrent: whether this is the current (latest) version
          - name / description: as of that version
          - savedBy / savedOn: who saved it and when (ISO 8601)
          - isDraft: whether the entry is unpublished working state rather than a
            committed snapshot. A draft has an empty `version` token because it is not
            separately retrievable — it is what the typed get tool returns when no
            `version` is passed. Only process models currently report a draft; a draft
            newer than the newest numbered version means unpublished work is pending.

        To retrieve an object as of a past version, copy the `version` token verbatim and
        pass it to the object's typed get tool (e.g. getExpressionRule, getInterface,
        getConstant, getRecordType, getProcessModel) as the `version` argument.
        The returned object can then be re-saved via its update tool to effectively restore
        that configuration.

        A portal carries two version tokens, and only the one here is a history
        coordinate: pass this `version` to getPortal, not the portal's own `versionId`,
        which is a rotating optimistic-concurrency token for updatePortal and deletePortal.

        The server resolves the object type from the UUID. Object types that do not maintain
        a version history (e.g. groups, folders) return an error.
        """
        try:
            resp = await list_object_versions.asyncio_detailed(uuid=uuid, client=client, limit=limit, offset=offset)
            status = resp.status_code.value if isinstance(resp.status_code, HTTPStatus) else int(resp.status_code)
            if status == 404:
                raise ToolError(
                    f"No version history available for {uuid}: object not found, type could "
                    "not be determined, or the type does not support version history "
                    "(e.g. groups, folders)."
                )
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Dependencies", "action_type": "GET"},
        annotations=ToolAnnotations(
            title="Get Object Dependents",
            readOnlyHint=True,
            destructiveHint=False,
            idempotentHint=True,
            openWorldHint=False,
        ),
    )
    async def getObjectDependents(object: str) -> dict:
        """Get every design object that references the given object — impact analysis.

        Answers "what breaks if I change or delete this", for any design object.

        object: either a design object UUID, or a fully-qualified data type name in
          braces, e.g. "{urn:com:appian:types:MyApp}OrderItem". One parameter for both,
          because that is the identifier space the dependency index itself uses — a data
          type's identifier *is* its qualified name. Copy either verbatim from a previous
          response, including the "uuid" of a dependent in this tool's own output.

        The response includes:
        - object: the identifier this reading is about, echoed back
        - dependents: array of objects that reference it, each with:
          - uuid: the dependent's identifier — a UUID for most types, a qualified type
            name for a DATA_TYPE. Either can be passed straight back as `object` to walk
            the next hop, so a reference graph can be traversed one edge at a time.
          - type: the dependent's type (e.g., FREEFORM_RULE, INTERFACE, PROCESS_MODEL,
            DATA_STORE, DATA_TYPE)
          - name: the dependent object's own name, or null if the index holds none.
            Null means unknown — it is never filled in with a stand-in label.
          - breadcrumb: where inside the dependent object the reference occurs, as a
            path of structural labels (e.g., "Expression Rule Definition > Line: 1")
        - totalCount: total number of dependents found

        Read name and breadcrumb together: name says which object to open, breadcrumb says
        where to look once inside it (which rule input, which line, which node). The
        breadcrumb's first segment is a structural label, not the object's name.

        For a UUID the server resolves the object type itself — documents, folders,
        portals, process-model folders and data stores included — so no type argument is
        needed. For a qualified name it accepts any type that resolves, system- and
        plugin-supplied ones included. Dependency runs from the embedder to
        the type embedded: a CDT with a field of another type is that type's dependent, so
        ask about the embedded type to find the CDTs using it. A deleted data type is
        refused rather than reported as having no dependents, because a deleted CDT is
        deactivated rather than removed and would otherwise answer with an empty list
        that reads as "nothing uses this".

        An empty list means the index records no consumers. Treat that as the index's
        reading, not as proof that deleting is safe.
        """
        try:
            resp = await get_object_dependents.asyncio_detailed(object_=object, client=client)
            status = resp.status_code.value if isinstance(resp.status_code, HTTPStatus) else int(resp.status_code)
            if status == 404:
                # The server's 404s are three different problems — no such object, an
                # object whose type the index does not cover, and a deleted data type —
                # and only its own message says which, so it is passed through rather
                # than restated.
                detail = resp.content.decode(errors="replace")[:500]
                raise ToolError(
                    f"No dependents could be read for {object}: {detail}"
                )
            if status == 503:
                raise ToolError("Design object search service is not available")
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e
