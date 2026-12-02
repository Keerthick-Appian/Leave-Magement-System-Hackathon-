"""Process Models domain MCP tools."""

from typing import Annotated

from fastmcp.exceptions import ToolError
from lcp_api_plugin_client.api.applications import (
    list_application_process_models,
)
from lcp_api_plugin_client.api.process_models import (
    create_process_model,
    create_process_model_node,
    delete_process_model,
    delete_process_model_node,
    get_process_model_by_uuid,
    get_process_model_node,
    get_process_model_node_type_schema,
    list_process_model_folders,
    list_process_model_node_types,
    list_process_model_nodes,
    list_process_models,
    test_process_model,
    update_process_model,
    update_process_model_node,
)
from lcp_api_plugin_client.models.create_process_model_request import (
    CreateProcessModelRequest,
)
from lcp_api_plugin_client.models.process_model_node_input import (
    ProcessModelNodeInput as SDKNodeInput,
)
from lcp_api_plugin_client.models.test_process_model_request import (
    TestProcessModelRequest,
)
from lcp_api_plugin_client.models.update_process_model_node_request import (
    UpdateProcessModelNodeRequest,
)
from lcp_api_plugin_client.models.update_process_model_request import (
    UpdateProcessModelRequest,
)
from lcp_api_plugin_client.types import UNSET
from mcp.types import ToolAnnotations
from pydantic import BeforeValidator, Field

from ..tool_checkpoints import (
    checkpoint_after_write,
    checkpoint_before_write,
    inject_checkpoint_uuids,
)
from . import (
    VersionIdGuard,
    _coerce_json_str_to_dict,
    _coerce_json_str_to_list,
    _safe_to_dict,
    tool_error,
    unwrap_response,
)
from .expression_fixups import auto_quote_record_type_refs, reject_no_uuid_record_refs
from .models import (
    FormConfigInput,
    NodeAssignmentInput,
    NodeDataInput,
    NodeDeadlineInput,
    NodeDecisionInput,
    NodeEscalationInput,
    NodeEventProducerInput,
    NodeExceptionFlowInput,
    NodeMultipleInstanceInput,
    ProcessModelConnectionInput,
    ProcessModelLaneInput,
    ProcessModelVariableInput,
)
from .models import (
    ProcessModelNodeInput as NodeInput,
)


def _to_dict(result):
    if isinstance(result, (dict, list)):
        return result
    return _safe_to_dict(result)


def _fix_expr(expr: str | None) -> str | None:
    """Auto-quote and reject no-UUID record type refs. Returns fixed expression or None."""
    if expr is None:
        return None
    fixed = auto_quote_record_type_refs(expr)
    reject_no_uuid_record_refs(fixed)
    return fixed


def _fix_node_data_dict(data_dict: dict) -> dict:
    """Apply expression fixups to all expression-valued fields in a serialized NodeDataInput dict.

    Walks inputs, outputs, customInputs, customOutputs and applies _fix_expr to
    their 'expression' and 'saveInto' fields.
    """
    for key in ("inputs", "outputs", "customInputs", "customOutputs"):
        params = data_dict.get(key)
        if not params:
            continue
        for param in params:
            if param.get("expression"):
                param["expression"] = _fix_expr(param["expression"])
            if param.get("saveInto"):
                param["saveInto"] = _fix_expr(param["saveInto"])
    return data_dict


def _fix_decision_dict(decision_dict: dict) -> dict:
    """Apply expression fixups to gateway condition expressions."""
    conditions = decision_dict.get("conditions")
    if not conditions:
        return decision_dict
    for condition in conditions:
        if condition.get("expression"):
            condition["expression"] = _fix_expr(condition["expression"])
    return decision_dict


async def _get_version_id(uuid: str, client) -> str | None:
    resp = await get_process_model_by_uuid.asyncio_detailed(uuid=uuid, client=client)
    return _safe_to_dict(unwrap_response(resp)).get("versionId")


def register_tools(mcp, client):
    @mcp.tool(
        meta={"object_type": "Process Model", "action_type": "GET"},
        annotations=ToolAnnotations(
            title="List Process Models",
            readOnlyHint=True,
            destructiveHint=False,
            idempotentHint=True,
            openWorldHint=False,
        ),
    )
    async def listProcessModels(
        appUuid: str,
        query: str | None = None,
        limit: int = 50,
        offset: int = 0,
    ) -> dict:
        """List Appian process models with optional filtering. Use appUuid to scope to an application."""
        try:
            if appUuid:
                resp = await list_application_process_models.asyncio_detailed(
                    app_uuid=appUuid,
                    client=client,
                    query=query or UNSET,
                    limit=limit,
                    offset=offset,
                )
            else:
                resp = await list_process_models.asyncio_detailed(
                    client=client,
                    query=query or UNSET,
                    limit=limit,
                    offset=offset,
                )
            return _to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Process Model", "action_type": "GET"},
        annotations=ToolAnnotations(
            title="List Process Model Folders",
            readOnlyHint=True,
            destructiveHint=False,
            idempotentHint=True,
            openWorldHint=False,
        ),
    )
    async def listProcessModelFolders(limit: int = 50, offset: int = 0) -> dict:
        """List top-level Process Model Folders. Use these as parentFolderUuid when creating process models. Regular folders cannot contain process models."""
        try:
            resp = await list_process_model_folders.asyncio_detailed(client=client, limit=limit, offset=offset)
            return _to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Process Model", "action_type": "GET"},
        annotations=ToolAnnotations(
            title="Get Process Model",
            readOnlyHint=True,
            destructiveHint=False,
            idempotentHint=True,
            openWorldHint=False,
        ),
    )
    async def getProcessModel(
        uuid: str,
        version: Annotated[
            str | None,
            Field(
                description="Retrieve a past version instead of the current one. Pass a "
                "`version` token from listObjectVersions verbatim (a dotted design version "
                "such as `1.0`). Omit for the current version."
            ),
        ] = None,
    ) -> dict:
        """Get a single Appian process model by UUID.

        Pass `version` (a token from listObjectVersions) to retrieve a past version;
        the result is a full snapshot of that version's configuration.

        Two read-only fields here are easy to mistake for others. `runtimeName` is the name a
        running *instance* takes, not the model's `name` — it may be an expression, and a
        leading `=` is what says so. `notificationSettings` is who the process *alerts*, not
        who does its work: node assignees are in `nodes[].assignment`. Read the
        `notify*` flags before acting on `recipientsExpression`, since an expression can be
        stored while the process alerts someone else. Neither field appears in
        listProcessModels; ask for the one model.
        """
        try:
            resp = await get_process_model_by_uuid.asyncio_detailed(
                uuid=uuid, client=client, version=version if version else UNSET
            )
            return _to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Process Model", "action_type": "CREATE"},
        annotations=ToolAnnotations(
            title="Create Process Model",
            readOnlyHint=False,
            destructiveHint=False,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def createProcessModel(
        name: Annotated[
            str | dict,
            BeforeValidator(_coerce_json_str_to_dict),
            Field(
                description="Process model name. Can be a simple string (stored in site's primary locale) or a dict mapping locale codes to localized names (e.g., {'en_US': 'Name', 'en_GB': 'Name'})."
            ),
        ],
        description: Annotated[
            str | dict,
            BeforeValidator(_coerce_json_str_to_dict),
            Field(
                description="Process model description. Can be a simple string (stored in site's primary locale) or a dict mapping locale codes to localized descriptions (e.g., {'en_US': 'Handles approvals', 'en_GB': 'Handles approvals'})."
            ),
        ],
        parentFolderUuid: Annotated[
            str,
            Field(description="Process Model Folder UUID (see listProcessModelFolders)"),
        ],
        errorAlertGroupUuid: Annotated[
            str, Field(description="Error alert group UUID (see getApplication defaultObjects.administratorsGroupUuid)")
        ],
        appUuid: Annotated[
            str,
            Field(
                description="Application UUID (see listApplications). Auto-adds created object to the app and applies the app's default security."
            ),
        ],
        processDisplayName: Annotated[
            str | dict | None,
            BeforeValidator(_coerce_json_str_to_dict),
            Field(
                description='Display name for running process instances — typically an expression (e.g. ="Order Approval - " & pp!starttime). Can be a simple string or a locale map.'
            ),
        ] = None,
        cleanupAction: Annotated[
            str | None,
            Field(description="Cleanup action: one of NO_CLEANUP, AUTO_ARCHIVE, AUTO_DELETE, or SYSTEM_DEFAULT."),
        ] = None,
        autoArchiveDelay: Annotated[
            int | None,
            Field(description="Days until completed process instances are auto-archived."),
        ] = None,
        autoDeleteDelay: Annotated[
            int | None,
            Field(description="Days until archived process instances are auto-deleted."),
        ] = None,
        alertConfigured: Annotated[
            bool | None,
            Field(
                description="Whether custom alert/notification settings are configured (true) or system defaults are used (false)."
            ),
        ] = None,
        alertUsesGroups: Annotated[
            bool | None,
            Field(
                description="Whether alert recipients are groups (true) or expressions (false). Only meaningful when alertConfigured is true."
            ),
        ] = None,
        alertRecipientExpression: Annotated[
            str | None,
            Field(
                description="SAIL expression for alert recipients. Required when setting alertConfigured=true with alertUsesGroups=false."
            ),
        ] = None,
    ) -> dict:
        """Create a new Appian process model.

        Appian validates the model before writing it: an invalid definition returns 400 with one `details` entry per problem and writes nothing, so fix those and resend rather than looking for a partly-created object.
        """
        try:
            nodes = [
                NodeInput(
                    id=1,
                    type="core.0",
                    name="Start",
                    coordinates=[100, 200],
                    connections=[ProcessModelConnectionInput(targetNodeId=2, activityChained=False)],
                ),
                NodeInput(
                    id=2,
                    type="core.1",
                    name="End",
                    coordinates=[300, 200],
                    connections=[],
                ),
            ]
            node_dicts = [n.model_dump(exclude_none=True) for n in nodes]
            # Build the body via from_dict (like updateProcessModel) so that name /
            # description are converted explicitly: _parse_name / _parse_description
            # turn a locale-map dict into the typed *NameType1 / *DescriptionType1
            # object, and leave a plain string as-is.
            body_fields = {
                k: v
                for k, v in {
                    "name": name,
                    "description": description,
                    "parentFolderUuid": parentFolderUuid,
                    "errorAlertGroupUuid": errorAlertGroupUuid,
                    "nodes": node_dicts,
                    "appUuid": appUuid,
                    "processDisplayName": processDisplayName,
                    "cleanupAction": cleanupAction,
                    "autoArchiveDelay": autoArchiveDelay,
                    "autoDeleteDelay": autoDeleteDelay,
                    "alertConfigured": alertConfigured,
                    "alertUsesGroups": alertUsesGroups,
                    "alertRecipientExpression": alertRecipientExpression,
                }.items()
                if v is not None
            }
            body = CreateProcessModelRequest.from_dict(body_fields)
            resp = await create_process_model.asyncio_detailed(client=client, body=body)
            result = _to_dict(unwrap_response(resp))
            created_uuid = result.get("uuid") if isinstance(result, dict) else None
            status_ckpt = await checkpoint_after_write("Process Model", created_uuid) if created_uuid else None
            return inject_checkpoint_uuids(result, None, status_ckpt)
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Process Model", "action_type": "DELETE"},
        annotations=ToolAnnotations(
            title="Delete Process Model",
            readOnlyHint=False,
            destructiveHint=True,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def deleteProcessModel(uuid: str) -> str:
        """Permanently delete an Appian process model."""
        try:
            resp = await delete_process_model.asyncio_detailed(uuid=uuid, client=client)
            unwrap_response(resp)
            return "Deleted successfully"
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Process Model", "action_type": "UPDATE"},
        annotations=ToolAnnotations(
            title="Update Process Model",
            readOnlyHint=False,
            destructiveHint=False,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def updateProcessModel(
        uuid: str,
        name: Annotated[
            str | dict | None,
            BeforeValidator(_coerce_json_str_to_dict),
            Field(
                description="Process model name. Can be a simple string (stored in site's primary locale) or a dict mapping locale codes to localized names."
            ),
        ] = None,
        description: Annotated[
            str | dict | None,
            BeforeValidator(_coerce_json_str_to_dict),
            Field(
                description="Process model description. Can be a simple string or a dict mapping locale codes to localized descriptions (e.g., {'en_US': 'Handles approvals'})."
            ),
        ] = None,
        processVariables: Annotated[
            list[ProcessModelVariableInput] | None,
            BeforeValidator(_coerce_json_str_to_list),
            Field(
                description="Process variables. Set isParameter=true to expose as inputs for record actions, subprocesses, or start forms. A subprocess node can map any variable of its child back out, parameter or not."
            ),
        ] = None,
        nodes: Annotated[
            list[NodeInput] | None,
            BeforeValidator(_coerce_json_str_to_list),
            Field(
                description="Process model nodes. Use listProcessModelNodeTypes for available types and getProcessModelNodeTypeSchema for node parameters."
            ),
        ] = None,
        lanes: Annotated[
            list[ProcessModelLaneInput] | None,
            BeforeValidator(_coerce_json_str_to_list),
            Field(
                description="Swimlanes for visual role-based organization. Replaces all existing lanes. Nodes reference lanes by index into this array."
            ),
        ] = None,
        startForm: Annotated[
            FormConfigInput | dict[str, FormConfigInput] | None,
            BeforeValidator(_coerce_json_str_to_dict),
            Field(
                description="Start form configuration. Can be a single FormConfig (stored in site's primary locale) or a dict mapping locale codes to FormConfig objects for multi-locale support. Use inputMap to map interface input names to PV names."
            ),
        ] = None,
        processDisplayName: Annotated[
            str | dict | None,
            BeforeValidator(_coerce_json_str_to_dict),
            Field(
                description='Display name for running process instances — typically an expression (e.g. ="Order Approval - " & pp!starttime). Can be a simple string or a locale map.'
            ),
        ] = None,
        cleanupAction: Annotated[
            str | None,
            Field(description="Cleanup action: one of NO_CLEANUP, AUTO_ARCHIVE, AUTO_DELETE, or SYSTEM_DEFAULT."),
        ] = None,
        autoArchiveDelay: Annotated[
            int | None,
            Field(description="Days until completed process instances are auto-archived."),
        ] = None,
        autoDeleteDelay: Annotated[
            int | None,
            Field(description="Days until archived process instances are auto-deleted."),
        ] = None,
        alertConfigured: Annotated[
            bool | None,
            Field(
                description="Whether custom alert/notification settings are configured (true) or system defaults are used (false)."
            ),
        ] = None,
        alertUsesGroups: Annotated[
            bool | None,
            Field(
                description="Whether alert recipients are groups (true) or expressions (false). Only meaningful when alertConfigured is true."
            ),
        ] = None,
        errorAlertGroupUuid: Annotated[
            str | None,
            Field(
                description="Group UUID for alert recipients. Required when alertConfigured=true and the PM uses group-based alerts (alertUsesGroups=true or already set to groups)."
            ),
        ] = None,
        alertRecipientExpression: Annotated[
            str | None,
            Field(
                description="SAIL expression for alert recipients. Required when setting alertConfigured=true with alertUsesGroups=false."
            ),
        ] = None,
        versionId: VersionIdGuard = None,
    ) -> dict:
        """Update an existing Appian process model. Only provided fields are changed.

        Appian validates the model before writing it: an invalid definition returns 400 with one `details` entry per problem and writes nothing, so fix those and resend rather than looking for a partly-created object. The stored version is left untouched.

        Use this tool for a change that is only valid as a whole — adding an End event together with the flow into it, for instance, which createProcessModelNode cannot express.
        """
        try:
            ckpt = await checkpoint_before_write("Process Model", uuid)
            # Handle nodes - model_dump recursively serializes nested forms (including
            # locale-map FormConfig values), so no per-form handling is needed here.
            node_dicts = None
            if nodes is not None:
                node_dicts = [n.model_dump(exclude_none=True) if isinstance(n, NodeInput) else n for n in nodes]
                # Apply expression fixups to data/decision within each node
                for nd in node_dicts:
                    if nd.get("data"):
                        nd["data"] = _fix_node_data_dict(nd["data"])
                    if nd.get("decision"):
                        nd["decision"] = _fix_decision_dict(nd["decision"])
            lane_dicts = [lane.model_dump(exclude_none=True) for lane in lanes] if lanes is not None else None
            # Handle startForm - can be a single FormConfig or a dict of locale -> FormConfig
            start_form_value = None
            if startForm is not None:
                if isinstance(startForm, dict):
                    # Dict of locale codes to FormConfig objects
                    start_form_value = {
                        locale: form.model_dump(exclude_none=True) for locale, form in startForm.items()
                    }
                else:
                    # Single FormConfigInput object
                    start_form_value = startForm.model_dump(exclude_none=True)

            body_dict = {
                k: v
                for k, v in {
                    "name": name,
                    "description": description,
                    "processVariables": [var.model_dump(exclude_none=True) for var in processVariables]
                    if processVariables is not None
                    else None,
                    "nodes": node_dicts,
                    "lanes": lane_dicts,
                    "startForm": start_form_value,
                    "processDisplayName": processDisplayName,
                    "cleanupAction": cleanupAction,
                    "autoArchiveDelay": autoArchiveDelay,
                    "autoDeleteDelay": autoDeleteDelay,
                    "alertConfigured": alertConfigured,
                    "alertUsesGroups": alertUsesGroups,
                    "errorAlertGroupUuid": errorAlertGroupUuid,
                    "alertRecipientExpression": alertRecipientExpression,
                    "versionId": versionId,
                }.items()
                if v is not None
            }
            previous_version_id = await _get_version_id(uuid, client)
            body = UpdateProcessModelRequest.from_dict(body_dict)
            resp = await update_process_model.asyncio_detailed(uuid=uuid, client=client, body=body)
            result = _to_dict(unwrap_response(resp))
            result["previousVersionId"] = previous_version_id
            status_ckpt = await checkpoint_after_write("Process Model", uuid)
            return inject_checkpoint_uuids(result, ckpt, status_ckpt)
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Process Model", "action_type": "GET"},
        annotations=ToolAnnotations(
            title="List Process Model Node Types",
            readOnlyHint=True,
            destructiveHint=False,
            idempotentHint=True,
            openWorldHint=False,
        ),
    )
    async def listProcessModelNodeTypes() -> dict:
        """List available process model node types from the palette.

        Returns all node types including built-in and plugin-provided smart services,
        with type (schema local ID), typeName (display name), category, and assignment mode.
        Use getProcessModelNodeTypeSchema to get the parameter schema for a specific type.

        Nodes with `deprecated: true` are outdated versions — always prefer the
        non-deprecated equivalent (e.g. use "Write Records and Related Records"
        instead of deprecated "Write Records").
        """
        try:
            resp = await list_process_model_node_types.asyncio_detailed(client=client)
            return _to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Process Model", "action_type": "GET"},
        annotations=ToolAnnotations(
            title="Get Process Model Node Type Schema",
            readOnlyHint=True,
            destructiveHint=False,
            idempotentHint=True,
            openWorldHint=False,
        ),
    )
    async def getProcessModelNodeTypeSchema(
        type: Annotated[
            str,
            Field(description="Node type schema local ID or display name (see listProcessModelNodeTypes)"),
        ],
        referenceUuid: Annotated[
            str,
            Field(
                description="UUID of the primary reference object (integration, subprocess PM, record type) for schema enrichment"
            ),
        ] = None,
        formInterfaceUuid: Annotated[
            str,
            Field(description="UUID of the form interface for attended nodes — adds form inputs to the schema"),
        ] = None,
    ) -> dict:
        """Get the parameter schema for a specific process model node type.

        Returns inputs, outputs, assignment mode, and descriptions for each parameter.
        Use referenceUuid to enrich the schema with context from a referenced object
        (e.g., integration inputs for Call Integration, subprocess PVs for Subprocess).
        Use formInterfaceUuid to discover form inputs for attended nodes (e.g., User Input Task).
        """
        try:
            resp = await get_process_model_node_type_schema.asyncio_detailed(
                type_=type,
                client=client,
                reference_uuid=referenceUuid or UNSET,
                form_interface_uuid=formInterfaceUuid or UNSET,
            )
            return _to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Process Model", "action_type": "GET"},
        annotations=ToolAnnotations(
            title="Test Process Model",
            readOnlyHint=False,
            destructiveHint=True,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def testProcessModel(
        uuid: str,
        inputs: Annotated[
            dict | None,
            Field(
                description="Key/value map of process parameter values to pass on start. "
                "These are literal values, not SAIL expressions. Temporal values use "
                '"yyyy-MM-dd" (Date), "yyyy-MM-dd HH:mm:ss" (Date and Time — the ISO "T" '
                'form is rejected), "HH:mm:ss" (Time). For a value whose type JSON cannot '
                "carry — anything inside a Map — use inputExpressions instead."
            ),
        ] = None,
        inputExpressions: Annotated[
            dict | None,
            Field(
                description="Key/value map of process parameters spelled as Appian "
                "EXPRESSIONS rather than JSON values. Use this for a value whose type JSON "
                "cannot carry: a JSON value has nowhere to put a type, so a top-level "
                "parameter gets its type from its own declaration but an entry inside a Map "
                "gets one from nobody and arrives as Text. A Map parameter given "
                "{'to': 'a@b.c'} reaches the process with that entry as Text (3), and no "
                "JSON spelling makes it an Email Address (34) — send "
                '{\'m\': \'a!map(to: toemailaddress("a@b.c"))\'} here instead. Each '
                "expression is evaluated once, server-side, in your own context. Send each "
                "parameter in exactly one of inputs and inputExpressions; one given in both "
                "is refused."
            ),
        ] = None,
        timeoutSeconds: Annotated[
            int | None,
            Field(description="Maximum time to wait for the process to complete. Default: 30. Max: 60."),
        ] = None,
        maxResponseSizeBytes: Annotated[
            int | None,
            Field(description="Maximum response size to return. Default: 5120 (5KB). Max: 1048576 (1MB)."),
        ] = None,
    ) -> dict:
        """Start a process model, wait for completion, and return process variable values. Only works for unattended process models (no user input tasks). Returns processId, status, and processVariables map."""
        try:
            body = TestProcessModelRequest(
                inputs=inputs or UNSET,
                input_expressions=inputExpressions or UNSET,
                timeout_seconds=timeoutSeconds if timeoutSeconds is not None else UNSET,
                max_response_size_bytes=maxResponseSizeBytes if maxResponseSizeBytes is not None else UNSET,
            )
            resp = await test_process_model.asyncio_detailed(uuid=uuid, client=client, body=body)
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Process Model", "action_type": "GET"},
        annotations=ToolAnnotations(
            title="List Process Model Nodes",
            readOnlyHint=True,
            destructiveHint=False,
            idempotentHint=True,
            openWorldHint=False,
        ),
    )
    async def listProcessModelNodes(processModelUuid: str) -> dict:
        """List all nodes in a process model with full configuration."""
        try:
            resp = await list_process_model_nodes.asyncio_detailed(uuid=processModelUuid, client=client)
            return _to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Process Model", "action_type": "GET"},
        annotations=ToolAnnotations(
            title="Get Process Model Node",
            readOnlyHint=True,
            destructiveHint=False,
            idempotentHint=True,
            openWorldHint=False,
        ),
    )
    async def getProcessModelNode(processModelUuid: str, nodeId: int) -> dict:
        """Get a single node with full configuration (data, forms, assignment, connections)."""
        try:
            resp = await get_process_model_node.asyncio_detailed(uuid=processModelUuid, node_id=nodeId, client=client)
            return _to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Process Model", "action_type": "UPDATE"},
        annotations=ToolAnnotations(
            title="Create Process Model Node",
            readOnlyHint=False,
            destructiveHint=False,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def createProcessModelNode(
        processModelUuid: str,
        id: int,
        type: str,
        name: Annotated[
            str | dict,
            BeforeValidator(_coerce_json_str_to_dict),
            Field(
                description="Node name. Can be a simple string (stored in site's primary locale) or a dict mapping locale codes to localized names."
            ),
        ],
        coordinates: list[int],
        description: Annotated[
            str | dict | None,
            BeforeValidator(_coerce_json_str_to_dict),
            Field(
                description="Optional per-node description. Distinct from the process-model-level description. Use it to document an individual node (e.g. why a gateway branches, or what a script node does). A simple string (site's primary locale) or a dict of locale codes to localized text (e.g., {'en_US': 'Routes high-value orders to manager'})."
            ),
        ] = None,
        connections: Annotated[
            list[ProcessModelConnectionInput] | None,
            Field(
                description="Outgoing connections. Each specifies targetNodeId and activityChained (required), plus optional overridesAssignment, synchronizeData, label, and the fromAnchor/toAnchor faces the flow is pinned to."
            ),
        ] = None,
        data: Annotated[
            NodeDataInput | None,
            Field(
                description="Data/Setup tab. Use getProcessModelNodeTypeSchema to discover inputs/outputs for the node type."
            ),
        ] = None,
        decision: Annotated[
            NodeDecisionInput | None,
            Field(description="Decision tab for gateways."),
        ] = None,
        assignment: Annotated[
            NodeAssignmentInput | None,
            Field(description="Assignment tab for activity nodes."),
        ] = None,
        forms: Annotated[
            FormConfigInput | dict[str, FormConfigInput] | None,
            BeforeValidator(_coerce_json_str_to_dict),
            Field(
                description="Forms tab for attended activity nodes. Can be a single FormConfig (stored in site's primary locale) or a dict mapping locale codes to FormConfig objects for multi-locale support."
            ),
        ] = None,
        multipleInstance: Annotated[
            NodeMultipleInstanceInput | None,
            Field(
                description="Other tab — Multiple Node Instances. Loops the node over a collection. Omit for a node that runs once."
            ),
        ] = None,
        escalations: Annotated[
            list[NodeEscalationInput] | None,
            Field(
                description="Escalations (an attended task's Escalations tab) — timed actions that fire while the node waits. Omit for a node with none. An EVENT_PRODUCER escalation fires the event in its eventProducer block."
            ),
        ] = None,
        eventProducers: Annotated[
            list[NodeEventProducerInput] | None,
            Field(
                description="Event producers — events the node fires as flow reaches it, rather than after a delay. Omit for a node with none. A Send Message Event node (type event.sendMessage) is configured entirely here."
            ),
        ] = None,
        deadline: Annotated[
            NodeDeadlineInput | None,
            Field(
                description="Task deadline config (Other tab) — marks when a task is overdue. Does not branch the flow. A RELATIVE deadline has time + units; an ABSOLUTE deadline has a time evaluating to a Date and Time. Omit for no deadline."
            ),
        ] = None,
        exceptionFlow: Annotated[
            NodeExceptionFlowInput | None,
            Field(
                description="Timer-driven exception flow (Other tab) — branches to a target node when a timer fires. Delay: delayFor + delayUnit for one unit, per-unit fields for mixed, or delayUntil for absolute. Unlike escalations which fire actions without branching, this creates an alternative execution path."
            ),
        ] = None,
        lane: Annotated[
            int | None,
            Field(
                description="Index into the process model's lanes array. Required if the process model has lanes, since Appian rejects a node that is in no lane."
            ),
        ] = None,
    ) -> dict:
        """Add a node to a process model. The agent must serialize per-node operations on the same PM.

        Appian validates the model before writing it: an invalid definition returns 400 with one `details` entry per problem and writes nothing, so fix those and resend rather than looking for a partly-created object.

        `connections` are outgoing only, so this tool cannot express the flow INTO the node it creates. An End event (`core.1`) needs an incoming flow to be publishable, so adding one here is always rejected — use updateProcessModel to add the End event and its incoming flow in one call. `type` must be a real node type; call listProcessModelNodeTypes if unsure, since an unknown type is rejected too.
        """
        try:
            ckpt = await checkpoint_before_write("Process Model", processModelUuid)
            node_dict = {
                "id": id,
                "type": type,
                "name": name,
                "coordinates": coordinates,
            }
            if description is not None:
                node_dict["description"] = description
            if lane is not None:
                node_dict["lane"] = lane
            if connections is not None:
                node_dict["connections"] = [c.model_dump(exclude_none=True) for c in connections]
            if data is not None:
                node_dict["data"] = _fix_node_data_dict(data.model_dump(exclude_none=True))
            if decision is not None:
                node_dict["decision"] = _fix_decision_dict(decision.model_dump(exclude_none=True))
            if assignment is not None:
                node_dict["assignment"] = assignment.model_dump(exclude_none=True)
            if multipleInstance is not None:
                node_dict["multipleInstance"] = multipleInstance.model_dump(exclude_none=True)
            if escalations is not None:
                node_dict["escalations"] = [e.model_dump(exclude_none=True) for e in escalations]
            if eventProducers is not None:
                node_dict["eventProducers"] = [p.model_dump(exclude_none=True) for p in eventProducers]
            if deadline is not None:
                node_dict["deadline"] = deadline.model_dump(exclude_none=True)
            if exceptionFlow is not None:
                node_dict["exceptionFlow"] = exceptionFlow.model_dump(exclude_none=True)
            if forms is not None:
                # Handle forms - can be a single FormConfig or a dict of locale -> FormConfig
                if isinstance(forms, dict):
                    node_dict["forms"] = {locale: form.model_dump(exclude_none=True) for locale, form in forms.items()}
                else:
                    node_dict["forms"] = forms.model_dump(exclude_none=True)

            previous_version_id = await _get_version_id(processModelUuid, client)
            body = SDKNodeInput.from_dict(node_dict)
            resp = await create_process_model_node.asyncio_detailed(uuid=processModelUuid, client=client, body=body)
            result = _to_dict(unwrap_response(resp))
            result["previousVersionId"] = previous_version_id
            status_ckpt = await checkpoint_after_write("Process Model", processModelUuid)
            return inject_checkpoint_uuids(result, ckpt, status_ckpt)
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Process Model", "action_type": "UPDATE"},
        annotations=ToolAnnotations(
            title="Update Process Model Node",
            readOnlyHint=False,
            destructiveHint=False,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def updateProcessModelNode(
        processModelUuid: str,
        nodeId: int,
        name: Annotated[
            str | dict | None,
            BeforeValidator(_coerce_json_str_to_dict),
            Field(
                description="Node name. Can be a simple string (stored in site's primary locale) or a dict mapping locale codes to localized names."
            ),
        ] = None,
        description: Annotated[
            str | dict | None,
            BeforeValidator(_coerce_json_str_to_dict),
            Field(
                description="Optional per-node description. Distinct from the process-model-level description. A simple string (site's primary locale) or a dict of locale codes to localized text (e.g., {'en_US': 'Routes high-value orders to manager'}). Omit to leave the current description unchanged."
            ),
        ] = None,
        coordinates: list[int] | None = None,
        connections: Annotated[
            list[ProcessModelConnectionInput] | None,
            Field(
                description="Outgoing connections — replaces all existing connections when provided. Each specifies targetNodeId and activityChained (required), plus optional overridesAssignment, synchronizeData, label, and the fromAnchor/toAnchor faces the flow is pinned to."
            ),
        ] = None,
        data: Annotated[
            NodeDataInput | None,
            Field(description="Data/Setup tab — full replacement of the data section when provided."),
        ] = None,
        decision: Annotated[
            NodeDecisionInput | None,
            Field(description="Decision tab — full replacement when provided."),
        ] = None,
        assignment: Annotated[
            NodeAssignmentInput | None,
            Field(description="Assignment tab — full replacement when provided."),
        ] = None,
        forms: Annotated[
            FormConfigInput | dict[str, FormConfigInput] | None,
            BeforeValidator(_coerce_json_str_to_dict),
            Field(
                description="Forms tab — full replacement when provided. Can be a single FormConfig (stored in site's primary locale) or a dict mapping locale codes to FormConfig objects for multi-locale support. Set to null to clear."
            ),
        ] = None,
        multipleInstance: Annotated[
            NodeMultipleInstanceInput | None,
            Field(
                description="Other tab — Multiple Node Instances. Full replacement when provided; a field omitted from the block reverts to its default rather than keeping its current value. Omit to leave the node's current MNI config alone; pass clearMultipleInstance=true to turn MNI off."
            ),
        ] = None,
        clearMultipleInstance: Annotated[
            bool,
            Field(
                description="Turn Multiple Node Instances off, so the node runs once. Omitting multipleInstance preserves the current config, which is why turning it off needs its own flag."
            ),
        ] = False,
        escalations: Annotated[
            list[NodeEscalationInput] | None,
            Field(
                description="Escalations (an attended task's Escalations tab) — replaces the whole list when provided. Omit to leave the node's current escalations alone; pass clearEscalations=true to remove them all. An escalation a read returned with no eventProducer, or with a FUNCTION/ACTOR recipient, may only be sent back verbatim."
            ),
        ] = None,
        clearEscalations: Annotated[
            bool,
            Field(
                description="Remove all of the node's escalations. Omitting escalations preserves the current list, which is why clearing them needs its own flag."
            ),
        ] = False,
        eventProducers: Annotated[
            list[NodeEventProducerInput] | None,
            Field(
                description="Event producers — the events the node fires as flow reaches it. Replaces the whole list when provided. Omit to leave the node's current event producers alone; pass clearEventProducers=true to remove them all."
            ),
        ] = None,
        clearEventProducers: Annotated[
            bool,
            Field(
                description="Remove all of the node's event producers. Omitting eventProducers preserves the current list, which is why clearing them needs its own flag. On a Send Message Event node this leaves a node that fires nothing."
            ),
        ] = False,
        deadline: Annotated[
            NodeDeadlineInput | None,
            Field(
                description="Task deadline config (Other tab) — marks when a task is overdue. Does not branch the flow. A RELATIVE deadline has time + units; an ABSOLUTE deadline has a time evaluating to a Date and Time. Omit to leave unchanged."
            ),
        ] = None,
        clearDeadline: Annotated[
            bool,
            Field(
                description="Remove the node's task deadline. Omitting deadline preserves the current config, which is why clearing it needs its own flag."
            ),
        ] = False,
        exceptionFlow: Annotated[
            NodeExceptionFlowInput | None,
            Field(
                description="Timer-driven exception flow (Other tab) — branches to a target node when a timer fires. Delay: delayFor + delayUnit for one unit, per-unit fields for mixed, or delayUntil for absolute. Omit to leave unchanged."
            ),
        ] = None,
        clearExceptionFlow: Annotated[
            bool,
            Field(
                description="Remove the node's exception flow. Omitting exceptionFlow preserves the current config, which is why clearing it needs its own flag."
            ),
        ] = False,
        lane: Annotated[
            int | None,
            Field(
                description="Index into the process model's lanes array — moves the node to that swimlane. Omit to leave the node's current lane unchanged."
            ),
        ] = None,
    ) -> dict:
        """Update a node's configuration. Only provided top-level fields are changed; omitted fields are preserved. type and id cannot be changed.

        Atomic: Appian's own publish validation runs before the save, so an update that would
        leave the model unpublishable is rejected with a 400 carrying Appian's reasons and nothing
        is saved. Clearing `connections` is the common way to trip this — it can strip the last
        flow into an End event.
        """
        try:
            ckpt = await checkpoint_before_write("Process Model", processModelUuid)
            body_dict = {}
            if lane is not None:
                body_dict["lane"] = lane
            if name is not None:
                body_dict["name"] = name
            if description is not None:
                body_dict["description"] = description
            if coordinates is not None:
                body_dict["coordinates"] = coordinates
            if connections is not None:
                body_dict["connections"] = [c.model_dump(exclude_none=True) for c in connections]
            if data is not None:
                body_dict["data"] = _fix_node_data_dict(data.model_dump(exclude_none=True))
            if decision is not None:
                body_dict["decision"] = _fix_decision_dict(decision.model_dump(exclude_none=True))
            if assignment is not None:
                body_dict["assignment"] = assignment.model_dump(exclude_none=True)
            if clearMultipleInstance:
                if multipleInstance is not None:
                    raise ToolError(
                        "clearMultipleInstance cannot be combined with multipleInstance: "
                        "pass the block to configure Multiple Node Instances, or the flag "
                        "alone to turn it off."
                    )
                # An explicit null is what the API reads as "turn MNI off"; omitting the
                # field preserves the node's current config.
                body_dict["multipleInstance"] = None
            elif multipleInstance is not None:
                body_dict["multipleInstance"] = multipleInstance.model_dump(exclude_none=True)
            if clearEscalations:
                if escalations is not None:
                    raise ToolError(
                        "clearEscalations cannot be combined with escalations: pass the list "
                        "to configure escalations, or the flag alone to remove them all."
                    )
                # An explicit empty list is what the API reads as "clear escalations";
                # omitting the field preserves the node's current list.
                body_dict["escalations"] = []
            elif escalations is not None:
                body_dict["escalations"] = [e.model_dump(exclude_none=True) for e in escalations]
            if clearEventProducers:
                if eventProducers is not None:
                    raise ToolError(
                        "clearEventProducers cannot be combined with eventProducers: pass the "
                        "list to configure event producers, or the flag alone to remove them all."
                    )
                # An explicit empty list is what the API reads as "clear event producers";
                # omitting the field preserves the node's current list.
                body_dict["eventProducers"] = []
            elif eventProducers is not None:
                body_dict["eventProducers"] = [p.model_dump(exclude_none=True) for p in eventProducers]
            if clearDeadline:
                if deadline is not None:
                    raise ToolError(
                        "clearDeadline cannot be combined with deadline: "
                        "pass the deadline to configure it, or the flag alone to remove it."
                    )
                body_dict["deadline"] = {"type": "NONE"}
            elif deadline is not None:
                body_dict["deadline"] = deadline.model_dump(exclude_none=True)
            if clearExceptionFlow:
                if exceptionFlow is not None:
                    raise ToolError(
                        "clearExceptionFlow cannot be combined with exceptionFlow: "
                        "pass the exception flow to configure it, or the flag alone to remove it."
                    )
                body_dict["exceptionFlow"] = None
            elif exceptionFlow is not None:
                body_dict["exceptionFlow"] = exceptionFlow.model_dump(exclude_none=True)
            if forms is not None:
                # Handle forms - can be a single FormConfig or a dict of locale -> FormConfig
                if isinstance(forms, dict):
                    body_dict["forms"] = {locale: form.model_dump(exclude_none=True) for locale, form in forms.items()}
                else:
                    body_dict["forms"] = forms.model_dump(exclude_none=True)

            previous_version_id = await _get_version_id(processModelUuid, client)
            body = UpdateProcessModelNodeRequest.from_dict(body_dict)
            resp = await update_process_model_node.asyncio_detailed(
                uuid=processModelUuid, node_id=nodeId, client=client, body=body
            )
            result = _to_dict(unwrap_response(resp))
            result["previousVersionId"] = previous_version_id
            status_ckpt = await checkpoint_after_write("Process Model", processModelUuid)
            return inject_checkpoint_uuids(result, ckpt, status_ckpt)
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Process Model", "action_type": "UPDATE"},
        annotations=ToolAnnotations(
            title="Delete Process Model Node",
            readOnlyHint=False,
            destructiveHint=False,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def deleteProcessModelNode(processModelUuid: str, nodeId: int) -> str:
        """Remove a node and clean up all incoming/outgoing connections.

        Refused with 400 and `details` if the remaining model would be invalid (a flow left
        dangling, an input reading a deleted node's output); the node stays and nothing is written.
        The commonest case is removing the last node that flows into an End event: delete that End
        event as well, or use updateProcessModel to make both changes in one call.
        """
        try:
            resp = await delete_process_model_node.asyncio_detailed(
                uuid=processModelUuid, node_id=nodeId, client=client
            )
            unwrap_response(resp)
            return "Deleted successfully"
        except Exception as e:
            raise tool_error(e) from e
