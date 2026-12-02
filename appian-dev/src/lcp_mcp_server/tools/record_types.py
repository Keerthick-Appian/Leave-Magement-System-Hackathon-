"""Record Types domain MCP tools."""

import asyncio
from collections import defaultdict
from typing import Annotated

from lcp_api_plugin_client.api.applications import list_application_record_types
from lcp_api_plugin_client.api.record_types import (
    add_record_type_action,
    add_record_type_field,
    add_record_type_relationship,
    add_record_type_user_filter,
    add_record_type_view,
    change_record_type_source,
    configure_record_events,
    create_record_type,
    delete_record_type,
    delete_record_type_action,
    delete_record_type_field,
    delete_record_type_relationship,
    delete_record_type_user_filter,
    delete_record_type_view,
    get_record_events_config,
    get_record_type_by_uuid,
    get_record_type_field,
    list_record_type_actions,
    list_record_type_fields,
    list_record_type_relationships,
    list_record_type_user_filters,
    list_record_type_views,
    list_record_types,
    reorder_record_type_views,
    update_record_type,
    update_record_type_action,
    update_record_type_field,
    update_record_type_relationship,
    update_record_type_user_filter,
    update_record_type_view,
)
from lcp_api_plugin_client.models.add_record_type_field_request import (
    AddRecordTypeFieldRequest,
)
from lcp_api_plugin_client.models.add_record_type_field_request_field_type import (
    AddRecordTypeFieldRequestFieldType,
)
from lcp_api_plugin_client.models.add_record_type_relationship_request import (
    AddRecordTypeRelationshipRequest,
)
from lcp_api_plugin_client.models.add_record_type_relationship_request_update_behavior import (
    AddRecordTypeRelationshipRequestUpdateBehavior,
)
from lcp_api_plugin_client.models.add_record_type_relationship_request_relationship_type import (
    AddRecordTypeRelationshipRequestRelationshipType,
)
from lcp_api_plugin_client.models.add_user_filter_request import (
    AddUserFilterRequest,
)
from lcp_api_plugin_client.models.add_user_filter_request_facet_type import (
    AddUserFilterRequestFacetType,
)
from lcp_api_plugin_client.models.add_user_filter_request_related_record_sort import (
    AddUserFilterRequestRelatedRecordSort,
)
from lcp_api_plugin_client.models.change_record_type_source_request import (
    ChangeRecordTypeSourceRequest,
)
from lcp_api_plugin_client.models.configure_record_events_request import (
    ConfigureRecordEventsRequest,
)
from lcp_api_plugin_client.models.create_record_action_request import (
    CreateRecordActionRequest,
)
from lcp_api_plugin_client.models.create_record_action_request_action_type import (
    CreateRecordActionRequestActionType,
)
from lcp_api_plugin_client.models.create_record_action_request_dialog_height import (
    CreateRecordActionRequestDialogHeight,
)
from lcp_api_plugin_client.models.create_record_action_request_dialog_width import (
    CreateRecordActionRequestDialogWidth,
)
from lcp_api_plugin_client.models.create_record_type_request import (
    CreateRecordTypeRequest,
)
from lcp_api_plugin_client.models.create_record_type_request_source_type import (
    CreateRecordTypeRequestSourceType,
)
from lcp_api_plugin_client.models.create_record_view_request import (
    CreateRecordViewRequest,
)
from lcp_api_plugin_client.models.create_record_view_request_launch_type import (
    CreateRecordViewRequestLaunchType,
)
from lcp_api_plugin_client.models.delete_record_type_field_request import (
    DeleteRecordTypeFieldRequest,
)
from lcp_api_plugin_client.models.facet_option import FacetOption
from lcp_api_plugin_client.models.facet_option_operator import FacetOptionOperator
from lcp_api_plugin_client.models.record_security_rule import RecordSecurityRule
from lcp_api_plugin_client.models.record_ui_security_mode import (
    RecordUiSecurityMode,
)
from lcp_api_plugin_client.models.reorder_record_views_request import (
    ReorderRecordViewsRequest,
)
from lcp_api_plugin_client.models.source_field_mapping import SourceFieldMapping
from lcp_api_plugin_client.models.update_record_action_request import (
    UpdateRecordActionRequest,
)
from lcp_api_plugin_client.models.update_record_action_request_dialog_height import (
    UpdateRecordActionRequestDialogHeight,
)
from lcp_api_plugin_client.models.update_record_action_request_dialog_width import (
    UpdateRecordActionRequestDialogWidth,
)
from lcp_api_plugin_client.models.update_record_type_field_request import (
    UpdateRecordTypeFieldRequest,
)
from lcp_api_plugin_client.models.update_record_type_field_request_field_type import (
    UpdateRecordTypeFieldRequestFieldType,
)
from lcp_api_plugin_client.models.update_record_type_relationship_request import (
    UpdateRecordTypeRelationshipRequest,
)
from lcp_api_plugin_client.models.update_record_type_relationship_request_update_behavior import (
    UpdateRecordTypeRelationshipRequestUpdateBehavior,
)
from lcp_api_plugin_client.models.update_record_type_relationship_request_relationship_type import (
    UpdateRecordTypeRelationshipRequestRelationshipType,
)
from lcp_api_plugin_client.models.update_record_type_request import (
    UpdateRecordTypeRequest,
)
from lcp_api_plugin_client.models.update_record_view_request import (
    UpdateRecordViewRequest,
)
from lcp_api_plugin_client.models.update_record_view_request_launch_type import (
    UpdateRecordViewRequestLaunchType,
)
from lcp_api_plugin_client.models.update_user_filter_request import (
    UpdateUserFilterRequest,
)
from lcp_api_plugin_client.models.update_user_filter_request_facet_type import (
    UpdateUserFilterRequestFacetType,
)
from lcp_api_plugin_client.models.update_user_filter_request_related_record_sort import (
    UpdateUserFilterRequestRelatedRecordSort,
)
from lcp_api_plugin_client.types import UNSET
from pydantic import BeforeValidator, Field

from ..tool_checkpoints import (
    checkpoint_before_write,
    checkpoint_after_write,
    inject_checkpoint_uuid,
    inject_checkpoint_uuids,
)
from ..validators import ValidationError
from fastmcp.exceptions import ToolError
from . import (
    VersionIdGuard,
    _coerce_json_str_to_list,
    _safe_to_dict,
    tool_error,
    unwrap_delete_response,
    unwrap_response,
)
from mcp.types import ToolAnnotations

from .expression_fixups import auto_quote_record_type_refs, reject_no_uuid_record_refs
from .models import (
    FacetOptionInput,
    RecordFieldInput,
    RelationshipInput,
    SecurityRuleInput,
    SourceFieldMappingInput,
    UiSecurityRuleInput,
)


def _fix_expr(expr: str | None) -> str | None:
    """Auto-quote and reject no-UUID record type refs. Returns fixed expression or None."""
    if expr is None:
        return None
    fixed = auto_quote_record_type_refs(expr)
    reject_no_uuid_record_refs(fixed)
    return fixed


def _to_dict(result):
    """Handle mixed return types: dict, list, or SDK model."""
    if isinstance(result, dict):
        return result
    if isinstance(result, list):
        return [r.to_dict() if hasattr(r, "to_dict") else r for r in result]
    return _safe_to_dict(result)


def _ensure_label_quoted(label: str | None) -> str | None:
    """Auto-wrap bare text labels as SAIL string literals.

    labelExpression fields are evaluated as SAIL expressions.  A bare word
    like ``Membership Status`` is NOT a valid string literal — it must be
    ``"Membership Status"`` (i.e. wrapped in escaped double-quotes).

    This helper detects common bare-text patterns and wraps them so the
    agent doesn't need to remember the quoting convention.
    """
    if label is None:
        return None
    stripped = label.strip()
    if not stripped:
        return label
    # Already a quoted string literal — leave it alone
    if stripped.startswith('"') and stripped.endswith('"'):
        return label
    # Looks like a SAIL expression (function call, operator, keyword) — leave it
    if any(c in stripped for c in ("(", "!", "=", "+", "&")):
        return label
    # Bare text — wrap as a SAIL string literal
    escaped = stripped.replace('"', '\\"')
    return f'"{escaped}"'


def _security_mode(securityMode: str | None):
    """Parse a securityMode, refusing an unknown one the way the server would.

    ``RecordUiSecurityMode(...)`` raises a bare ValueError, which never reaches the
    server and which ``tool_error`` classifies as "Unexpected error" — telling an agent
    its own input mistake is a server fault, and naming a generated Python class it has
    no way to enumerate. The wording here is the plugin's own
    (``RecordUiSecurityMode.decide``), so a caller gets the same answer whichever side
    catches it, and gets the two valid values rather than being left to guess.

    Worth having because the likeliest wrong value is a real name for this concept:
    the mode is stored internally as ``GUIDED`` and only called ``RULES`` at the API.
    """
    if securityMode is None:
        return UNSET
    normalized = securityMode.strip().upper()
    try:
        return RecordUiSecurityMode(normalized)
    except ValueError:
        valid = ", ".join(m.value for m in RecordUiSecurityMode)
        raise ToolError(f"Invalid securityMode: '{securityMode}'. Valid values are: {valid}") from None


async def _get_version_id(uuid: str, client) -> str | None:
    resp = await get_record_type_by_uuid.asyncio_detailed(uuid=uuid, client=client)
    return _safe_to_dict(unwrap_response(resp)).get("versionId")


def _parse_update_behavior(enum_cls, value):
    """Convert an updateBehavior string to the SDK enum, or raise an error naming the valid values."""
    try:
        return enum_cls(str(value).strip().upper())
    except ValueError:
        raise ValueError(f"updateBehavior must be CASCADING or NON_CASCADING (got {value!r}).") from None


def register_tools(mcp, client):
    # Per-record-type lock to serialize mutations (prevents parallel calls from racing)
    _rt_locks: dict[str, asyncio.Lock] = defaultdict(asyncio.Lock)

    @mcp.tool(
        meta={"object_type": "Record Type", "action_type": "GET"},
        annotations=ToolAnnotations(
            title="List Record Types",
            readOnlyHint=True,
            destructiveHint=False,
            idempotentHint=True,
            openWorldHint=False,
        ),
    )
    async def listRecordTypes(
        appUuid: str,
        query: str | None = None,
        limit: int = 50,
        offset: int = 0,
        uuids: str | None = None,
    ) -> dict:
        """List Appian record types with optional filtering. Use appUuid to scope to an application.

        Each record type includes a typeReference field that can be used as the type value
        when creating process model variables, expression rule inputs, or interface inputs.
        """
        try:
            if appUuid:
                resp = await list_application_record_types.asyncio_detailed(
                    app_uuid=appUuid,
                    client=client,
                    query=query or UNSET,
                    limit=limit,
                    offset=offset,
                )
            else:
                resp = await list_record_types.asyncio_detailed(
                    client=client,
                    query=query or UNSET,
                    limit=limit,
                    offset=offset,
                    uuids=uuids or UNSET,
                )
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Record Type", "action_type": "GET"},
        annotations=ToolAnnotations(
            title="Get Record Type",
            readOnlyHint=True,
            destructiveHint=False,
            idempotentHint=True,
            openWorldHint=False,
        ),
    )
    async def getRecordType(
        uuid: str,
        version: Annotated[
            str | None,
            Field(
                description="Retrieve a past version instead of the current one. Pass a "
                "`version` token from listObjectVersions verbatim. Omit for the current version."
            ),
        ] = None,
    ) -> dict:
        """Get a single Appian record type by UUID.

        The response includes sourceType, tableName, dataSourceName, schema, and fields
        at the top level. For DATABASE-backed types, tableName and dataSourceName are populated;
        for other source types they are null. Field objects include isUnique, sourceFieldName,
        and sourceFieldType (the concrete DB column type, e.g. VARCHAR(255)).

        The response also includes a typeReference field — use this value as the type when
        creating process model variables, expression rule inputs, or interface inputs
        typed as this record type.

        The response includes listViewTemplateExpr — the expression that renders the record
        list (the grid, cards or feed a site's record list page shows), in display form. It is
        read-only and is the whole record list configuration; there is no write for it.
        Absent when the record type has no record list expression.

        The response includes listColumns — an array of field UUIDs for columns in the record
        list grid. It is read out of listViewTemplateExpr rather than stored separately, and it
        is a PARTIAL reading: a column is named here only if its LABEL is that field's
        displayName reference, which is what Designer's column picker and this API's own writer
        emit. A column labelled with typed text is a real column that this array omits — over
        one environment's 169 grid record lists, 104 reported an empty listColumns while all of
        them did configure columns. So do NOT read an empty listColumns as "this record list has
        no columns", and do not read its length as a column count; read listViewTemplateExpr for
        what the list shows. listColumns is, however, the only form createRecordType and
        updateRecordType accept.

        The response includes searchConfiguration when the record type has one — which of its
        field values a search box matches (searchFields, each a fieldUuid plus the
        relationshipPath traversed to reach it) and the box's placeholder expression. It is
        read-only; updateRecordType neither accepts nor disturbs it. Absent means the platform
        chooses both, which is also what an all-default configuration means.

        The response includes isSynced, isDataFabric and canUseFieldReferences — three
        read-only flags the platform's own rules read to decide whether a record-backed
        component may use this record type and whether a write to it is allowed. isSynced is a
        different question from sourceType: sourceType says where the rows come from, isSynced
        says whether they are replicated into the sync store. isSynced implies isDataFabric.
        A missing flag means the server could not report it and must NOT be read as false —
        false says the server checked; absent says it did not answer.

        The response includes securityRules, the record-level security rules in evaluation
        order. Each carries its own uuid and isActive; updateRecordType replaces the whole
        list, so start from what is read here and echo the uuids of the rules you keep.
        A rule flagged unsupportedFilter or unsupportedMembership is reported for less than
        it stores and is refused on write.

        Appian provides built-in system record types: SYSTEM_RECORD_TYPE_USER (Users)
        and SYSTEM_RECORD_TYPE_DOCUMENT (Documents). Use these UUIDs to look up their
        fields for relationship creation.
        """
        try:
            resp = await get_record_type_by_uuid.asyncio_detailed(
                uuid=uuid, client=client, version=version if version else UNSET
            )
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e

    VALID_SOURCE_TYPES = {"DATABASE", "WEB_SERVICE", "PROCESS", "SALESFORCE"}

    @mcp.tool(
        meta={"object_type": "Record Type", "action_type": "CREATE"},
        annotations=ToolAnnotations(
            title="Create Record Type",
            readOnlyHint=False,
            destructiveHint=False,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def createRecordType(
        name: str,
        sourceType: Annotated[
            str,
            Field(
                description=(
                    "The type of data source. DATABASE connects to or creates a database table "
                    "(use createTable to control DDL). "
                    "Valid values: DATABASE, WEB_SERVICE, PROCESS, SALESFORCE."
                )
            ),
        ],
        appUuid: Annotated[
            str,
            Field(
                description="Application UUID (see listApplications). Auto-adds created object to the app and applies the app's default security."
            ),
        ],
        createTable: Annotated[
            bool,
            Field(
                description=(
                    "Whether Appian creates the database table (mirrors the 'Create Table' "
                    "checkbox in Appian Designer). When true, the table is created from fields "
                    "and an 'id' primary key is added for you. When false, the record type is "
                    "built on a table that ALREADY EXISTS: tableName is required and names it, "
                    "fieldMappings is required and names the columns to map as fields, and "
                    "passing fields is an error — a field here has to name the column it reads. "
                    "Call listDatabaseTableColumns first to see the columns, the field name and "
                    "type each would map to, and whether the table can back a record type at all."
                )
            ),
        ] = True,
        tableName: Annotated[
            str,
            Field(
                description=(
                    "The table to use. With createTable=True, the table to create (defaults to "
                    "snake_case of the record type name). With createTable=False, required: the "
                    "existing table or view to build on (see listDatabaseTables)."
                )
            ),
        ] = None,
        dataSourceName: Annotated[
            str,
            Field(
                description=(
                    "DATABASE: the data source the table is created in or connected to — a "
                    "JNDI-style key such as 'jdbc/Appian'. Call listDataSources to see the valid "
                    "values. Optional when the environment has exactly one "
                    "data source available to record types; required when it has more than one, "
                    "since not every data source permits table creation."
                )
            ),
        ] = None,
        schema: Annotated[
            str,
            Field(description="DATABASE: schema name. CDM: auto-resolved if omitted."),
        ] = None,
        recordIdColumn: Annotated[
            str,
            Field(
                description=(
                    "createTable=False only: the column that identifies a row. Required when the "
                    "table reports no primary key (a view, typically); ignored when it has one. "
                    "A column with no uniqueness constraint is accepted with a warning — "
                    "uniqueness could not be verified."
                )
            ),
        ] = None,
        fieldMappings: Annotated[
            list[SourceFieldMappingInput] | None,
            BeforeValidator(_coerce_json_str_to_list),
            Field(
                description=(
                    "createTable=False only, and required there: the columns to map as record "
                    "fields, one entry per column you want. A column with no entry becomes no "
                    "field — record fields are rarely one per column of the table. Each entry "
                    "names its column in sourceFieldName and may set fieldName, displayName and "
                    "type; a record field name never has to equal its column name. The record id "
                    "column is mapped even when unnamed, since a record type needs one."
                )
            ),
        ] = None,
        description: str | None = None,
        pluralName: Annotated[str, Field(description="Plural display name for the record type.")] = None,
        fields: Annotated[
            list[RecordFieldInput] | None,
            BeforeValidator(_coerce_json_str_to_list),
        ] = None,
        relationships: Annotated[
            list[RelationshipInput] | None,
            BeforeValidator(_coerce_json_str_to_list),
            Field(
                description=(
                    "Relationships to wire after creation. Uses sourceFieldName (resolved to UUID "
                    "from the creation response) and targetFieldName (resolved from target record type). "
                    "Both source and target record types must exist. "
                    "Pass targetRecordTypeUuid as SYSTEM_RECORD_TYPE_USER for User relationships."
                )
            ),
        ] = None,
        listColumns: Annotated[
            list[str] | None,
            Field(
                description=(
                    "Field names to display as columns in the record list grid, in display order. "
                    "References fieldName values from the fields parameter. "
                    "Example: ['customerName', 'status', 'amount']. "
                    "If omitted, no list columns are configured (grid shows empty until configured)."
                )
            ),
        ] = None,
    ) -> dict:
        """Create a new Appian record type.

        Optionally pass fields to create them in one call (avoids separate addRecordTypeField calls).
        Optionally pass relationships to wire after creation using field names as placeholders.
        Optionally pass listColumns to configure which fields appear in the record list grid.

        To build on a table that already exists, pass createTable=False with tableName and
        fieldMappings. On that path fieldMappings is required and is the list of columns to
        map as fields — one entry per column you want, naming it in sourceFieldName, plus an
        optional fieldName/displayName/type. A column you do not name becomes no field:
        record fields are rarely one per column of the table behind them. The table's record
        id column is mapped whether or not you name it, with a warning saying so. fields is
        refused on this path, since a field here has to name the column it reads.

        Call listDatabaseTableColumns first: it reports every column with the field name and
        type an entry would default to, and whether the table can back a record type at all.
        listDataSources and listDatabaseTables find the data source and table themselves.
        """
        try:
            # Validate sourceType
            normalized_source_type = sourceType.strip().upper()
            if normalized_source_type not in VALID_SOURCE_TYPES:
                raise ValidationError(
                    f"Invalid sourceType: '{sourceType}'. Valid values are: {', '.join(sorted(VALID_SOURCE_TYPES))}"
                )

            from lcp_api_plugin_client.models.record_type_field_definition import (
                RecordTypeFieldDefinition,
            )

            source_type_enum = CreateRecordTypeRequestSourceType(normalized_source_type)

            # Auto-inject primary key if createTable=true and no PK in fields
            if createTable and fields is not None:
                has_pk = any(f.isPrimaryKey for f in fields)
                if not has_pk:
                    id_field = next((f for f in fields if f.fieldName == "id"), None)
                    if id_field:
                        # id field exists without isPrimaryKey — set it
                        id_field.isPrimaryKey = True
                    else:
                        # No id field at all — prepend one
                        pk_field = RecordFieldInput(fieldName="id", fieldType="INTEGER", isPrimaryKey=True)
                        fields = [pk_field] + list(fields)

            field_models = (
                [RecordTypeFieldDefinition.from_dict(f.model_dump(exclude_none=True)) for f in fields]
                if fields is not None
                else UNSET
            )

            mapping_models = (
                [SourceFieldMapping.from_dict(m.model_dump(exclude_none=True)) for m in fieldMappings]
                if fieldMappings is not None
                else UNSET
            )

            body = CreateRecordTypeRequest(
                name=name,
                source_type=source_type_enum,
                create_table=createTable,
                table_name=tableName or UNSET,
                data_source_name=dataSourceName or UNSET,
                schema=schema or UNSET,
                record_id_column=recordIdColumn or UNSET,
                field_mappings=mapping_models,
                description=description or UNSET,
                plural_name=pluralName or UNSET,
                app_uuid=appUuid,
                fields=field_models,
            )
            resp = await create_record_type.asyncio_detailed(client=client, body=body)
            result = _safe_to_dict(unwrap_response(resp))

            # Wire relationships if provided
            if relationships and isinstance(result, dict) and "uuid" in result:
                rel_results = await _wire_relationships(client, result, relationships)
                if rel_results:
                    failed = [r for r in rel_results if "error" in r]
                    result["relationshipsWired"] = rel_results
                    if failed:
                        result["relationshipErrors"] = failed

            # Configure list columns if provided
            if listColumns and isinstance(result, dict) and "uuid" in result:
                record_uuid = result["uuid"]
                source_fields = result.get("fields") or []
                field_name_to_uuid = {
                    f["fieldName"]: f["uuid"] for f in source_fields if "fieldName" in f and "uuid" in f
                }
                col_uuids = []
                col_errors = []
                for col_name in listColumns:
                    field_uuid = field_name_to_uuid.get(col_name)
                    if field_uuid:
                        col_uuids.append(field_uuid)
                    else:
                        col_errors.append(f"Field '{col_name}' not found. Available: {list(field_name_to_uuid.keys())}")
                if col_errors:
                    result["listColumnErrors"] = col_errors
                if col_uuids:
                    try:
                        # Call update with just listColumns (field UUIDs)
                        update_body = UpdateRecordTypeRequest(
                            version_id=UNSET,
                            name=UNSET,
                            description=UNSET,
                            plural_name=UNSET,
                            security_rules=UNSET,
                            security_expression=UNSET,
                            title_expression=UNSET,
                            hide_record_header=UNSET,
                            hide_news_view=UNSET,
                            hide_related_actions_view=UNSET,
                            list_columns=col_uuids,
                        )
                        cols_resp = await update_record_type.asyncio_detailed(
                            uuid=record_uuid, client=client, body=update_body
                        )
                        cols_result = _safe_to_dict(unwrap_response(cols_resp))
                        if isinstance(cols_result, dict):
                            result["listColumns"] = cols_result.get("listColumns", col_uuids)
                            # Propagate _warnings from the typed SDK model
                            if cols_result.get("_warnings"):
                                result["_warnings"] = result.get("_warnings", []) + cols_result["_warnings"]
                    except Exception as e:
                        result["listColumnErrors"] = result.get("listColumnErrors", []) + [str(e)]

            created_uuid = result.get("uuid") if isinstance(result, dict) else None
            status_ckpt = await checkpoint_after_write("Record Type", created_uuid) if created_uuid else None
            return inject_checkpoint_uuids(result, None, status_ckpt)
        except ValidationError as ve:
            raise ToolError(str(ve)) from ve
        except Exception as e:
            raise tool_error(e) from e

    async def _wire_relationships(
        client,
        creation_result: dict,
        relationships: list[RelationshipInput],
    ) -> list[dict]:
        """Resolve field-name placeholders to UUIDs and wire relationships."""
        record_uuid = creation_result["uuid"]
        source_fields = creation_result.get("fields") or []
        version_id = creation_result.get("versionId")

        # Build name→uuid map for source record type fields
        source_field_map = {f["fieldName"]: f["uuid"] for f in source_fields if "fieldName" in f and "uuid" in f}

        results = []
        for rel in relationships:
            # Resolve source field UUID
            source_uuid = source_field_map.get(rel.sourceFieldName)
            if not source_uuid:
                results.append(
                    {
                        "relationshipName": rel.relationshipName,
                        "error": f"Field '{rel.sourceFieldName}' not found in creation response. Available: {list(source_field_map.keys())}",
                    }
                )
                continue

            # Resolve target field UUID
            target_uuid = rel.targetRecordTypeUuid
            target_field_uuid = None

            # Handle system record types
            if target_uuid == "SYSTEM_RECORD_TYPE_USER":
                target_field_uuid = "SYSTEM_RECORD_TYPE_USER_FIELD_username"
            elif target_uuid == "SYSTEM_RECORD_TYPE_DOCUMENT":
                target_field_uuid = "SYSTEM_RECORD_TYPE_DOCUMENT_FIELD_id"
            else:
                # Fetch target record type to resolve field name → UUID
                target_resp = await get_record_type_by_uuid.asyncio_detailed(uuid=target_uuid, client=client)
                target_rt = _safe_to_dict(unwrap_response(target_resp))
                if isinstance(target_rt, dict):
                    target_fields = target_rt.get("fields") or []
                    target_field_map = {
                        f["fieldName"]: f["uuid"] for f in target_fields if "fieldName" in f and "uuid" in f
                    }
                    target_field_uuid = target_field_map.get(rel.targetFieldName)
                    if not target_field_uuid:
                        results.append(
                            {
                                "relationshipName": rel.relationshipName,
                                "error": f"Target field '{rel.targetFieldName}' not found on record type {target_uuid}. Available: {list(target_field_map.keys())}",
                            }
                        )
                        continue

            if not target_field_uuid:
                results.append(
                    {
                        "relationshipName": rel.relationshipName,
                        "error": "Could not resolve target field UUID",
                    }
                )
                continue

            # Wire the relationship
            rel_type_enum = AddRecordTypeRelationshipRequestRelationshipType(rel.relationshipType.strip().upper())
            body = AddRecordTypeRelationshipRequest(
                version_id=version_id or UNSET,
                relationship_name=rel.relationshipName,
                source_record_type_field_uuid=source_uuid,
                target_record_type_field_uuid=target_field_uuid,
                target_record_type_uuid=target_uuid,
                relationship_type=rel_type_enum,
            )
            try:
                async with _rt_locks[record_uuid]:
                    resp = await add_record_type_relationship.asyncio_detailed(
                        uuid=record_uuid, client=client, body=body
                    )
                    rel_result = unwrap_response(resp)
                    rel_dict = rel_result if isinstance(rel_result, dict) else _safe_to_dict(rel_result)
                    # Update versionId for next relationship
                    if isinstance(rel_dict, dict) and "versionId" in rel_dict:
                        version_id = rel_dict["versionId"]
                    results.append({"relationshipName": rel.relationshipName, "success": True})
            except Exception as e:
                results.append({"relationshipName": rel.relationshipName, "error": str(e)})

        return results

    @mcp.tool(
        meta={"object_type": "Record Type", "action_type": "UPDATE"},
        annotations=ToolAnnotations(
            title="Update Record Type",
            readOnlyHint=False,
            destructiveHint=False,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def updateRecordType(
        uuid: str,
        name: str | None = None,
        description: str | None = None,
        pluralName: Annotated[str, Field(description="Plural display name for the record type.")] = None,
        securityRules: Annotated[
            list[SecurityRuleInput] | None,
            BeforeValidator(_coerce_json_str_to_list),
            Field(
                description="Full replacement of security rules. List order = evaluation order (first match wins). Empty list clears all rules. Echo each rule's uuid back to update it in place — a rule sent without one is created fresh, so read the rules first and keep the uuids of the ones you are not replacing. Check unsupportedFilter and unsupportedMembership before writing: either flag means the rule is refused, and the way to leave it alone is to omit securityRules entirely."
            ),
        ] = None,
        securityExpression: Annotated[
            str,
            Field(
                description="SAIL expression for record-level security. Set to null to clear. Omit to preserve current value. Record types using expressions cannot be referenced via RELATED_RECORDS membership."
            ),
        ] = None,
        titleExpression: Annotated[
            str | None,
            Field(
                description="SAIL expression for the record title. Format: rv!record['recordType!{uuid}RecordName.fields.{fieldUuid}fieldName']. Pass empty string to clear. Omit to preserve current value."
            ),
        ] = None,
        hideRecordHeader: Annotated[
            bool | None,
            Field(
                description="Whether to hide the default record header on record views. Requires at least one record view to be configured."
            ),
        ] = None,
        hideNewsView: Annotated[
            bool | None,
            Field(description="Whether to hide the News view tab on this record type."),
        ] = None,
        hideRelatedActionsView: Annotated[
            bool | None,
            Field(description="Whether to hide the Related Actions view tab on this record type."),
        ] = None,
        listColumns: Annotated[
            list[str] | None,
            Field(
                description=(
                    "Field names to display as columns in the record list grid, in display order. "
                    "References fieldName values from the record type's fields. "
                    "Example: ['customerName', 'status', 'amount']. "
                    "Full replacement — the provided list becomes the complete column set. "
                    "Omit to leave columns unchanged."
                )
            ),
        ] = None,
        versionId: VersionIdGuard = None,
    ) -> dict:
        """Update an existing Appian record type. Only provided fields are changed."""
        try:
            ckpt = await checkpoint_before_write("Record Type", uuid)
            # Determine if any actual record type fields are being updated
            has_rt_updates = any(
                [
                    name is not None,
                    description is not None,
                    pluralName is not None,
                    securityRules is not None,
                    securityExpression is not None,
                    titleExpression is not None,
                    hideRecordHeader is not None,
                    hideNewsView is not None,
                    hideRelatedActionsView is not None,
                ]
            )

            result = {}
            previous_version_id = versionId or await _get_version_id(uuid, client)

            # Resolve listColumns field names → UUIDs if provided
            resolved_column_uuids = None
            col_errors = []
            if listColumns is not None:
                # Fetch the record type to resolve field names
                rt_resp = await get_record_type_by_uuid.asyncio_detailed(uuid=uuid, client=client)
                rt_data = _safe_to_dict(unwrap_response(rt_resp))
                source_fields = rt_data.get("fields") or [] if isinstance(rt_data, dict) else []
                field_name_to_uuid = {
                    f["fieldName"]: f["uuid"] for f in source_fields if "fieldName" in f and "uuid" in f
                }
                resolved_column_uuids = []
                for col_name in listColumns:
                    field_uuid = field_name_to_uuid.get(col_name)
                    if field_uuid:
                        resolved_column_uuids.append(field_uuid)
                    else:
                        col_errors.append(f"Field '{col_name}' not found. Available: {list(field_name_to_uuid.keys())}")

            if has_rt_updates:
                # Convert SecurityRuleInput models to SDK RecordSecurityRule models
                sdk_security_rules = (
                    [RecordSecurityRule.from_dict(r.model_dump(exclude_none=True)) for r in securityRules]
                    if securityRules is not None
                    else UNSET
                )

                # securityExpression: None = clear, UNSET = don't change
                sdk_security_expression = securityExpression if securityExpression is not None else UNSET

                body = UpdateRecordTypeRequest(
                    version_id=versionId or UNSET,
                    name=name or UNSET,
                    description=description or UNSET,
                    plural_name=pluralName or UNSET,
                    security_rules=sdk_security_rules,
                    security_expression=sdk_security_expression,
                    # titleExpression: empty string = clear, None = don't change, string = set
                    title_expression=None
                    if titleExpression == ""
                    else (titleExpression if titleExpression is not None else UNSET),
                    hide_record_header=hideRecordHeader if hideRecordHeader is not None else UNSET,
                    hide_news_view=hideNewsView if hideNewsView is not None else UNSET,
                    hide_related_actions_view=hideRelatedActionsView if hideRelatedActionsView is not None else UNSET,
                    list_columns=resolved_column_uuids if resolved_column_uuids is not None else UNSET,
                )

                resp = await update_record_type.asyncio_detailed(uuid=uuid, client=client, body=body)
                result = _safe_to_dict(unwrap_response(resp))
            else:
                # listColumns-only update — still need to call the update endpoint
                body = UpdateRecordTypeRequest(
                    version_id=versionId or UNSET,
                    name=UNSET,
                    description=UNSET,
                    plural_name=UNSET,
                    security_rules=UNSET,
                    security_expression=UNSET,
                    title_expression=UNSET,
                    hide_record_header=UNSET,
                    hide_news_view=UNSET,
                    hide_related_actions_view=UNSET,
                    list_columns=resolved_column_uuids if resolved_column_uuids is not None else UNSET,
                )

                resp = await update_record_type.asyncio_detailed(uuid=uuid, client=client, body=body)
                result = _safe_to_dict(unwrap_response(resp))

            result["previousVersionId"] = previous_version_id
            if col_errors:
                result["listColumnErrors"] = col_errors

            status_ckpt = await checkpoint_after_write("Record Type", uuid)
            return inject_checkpoint_uuids(result, ckpt, status_ckpt)
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Record Type", "action_type": "UPDATE"},
        annotations=ToolAnnotations(
            title="Change Record Type Source",
            readOnlyHint=False,
            destructiveHint=False,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def changeRecordTypeSource(
        uuid: str,
        tableName: Annotated[
            str,
            Field(description=("The table or view to move the record type onto (see listDatabaseTables).")),
        ],
        dataSourceName: Annotated[
            str,
            Field(
                description=(
                    "The data source the target table is in, from listDataSources. Defaults to "
                    "the one the record type already reads, so a move within the same database "
                    "need not name it."
                )
            ),
        ] = None,
        schema: Annotated[
            str,
            Field(description="The schema the target table is in. Defaults to the data source's default schema."),
        ] = None,
        recordIdColumn: Annotated[
            str,
            Field(
                description=(
                    "The column that identifies a row. Required only when the target reports no "
                    "primary key (a view, typically); ignored when it has one."
                )
            ),
        ] = None,
        fieldMappings: Annotated[
            list[SourceFieldMappingInput] | None,
            BeforeValidator(_coerce_json_str_to_list),
            Field(
                description=(
                    "Explicit column choices, applied before any automatic matching. This is how "
                    "an existing field moves onto a differently-named column: set fieldName to "
                    "the field and sourceFieldName to the target column. Also how a target "
                    "column is left unmapped (include=False)."
                )
            ),
        ] = None,
        addNewColumnsAsFields: Annotated[
            bool,
            Field(
                description=(
                    "Whether target columns that no field reads become new fields. False by "
                    "default: a record type's fields are rarely one per column of its table, so "
                    "a column nothing asked for is reported under columnsIgnored rather than "
                    "added. Name the columns you want in fieldMappings, or set this to True to "
                    "map every one of them. The record id column is added either way."
                )
            ),
        ] = False,
        dryRun: Annotated[
            bool,
            Field(
                description=(
                    "When True, returns the same report — and the same refusals — without "
                    "changing anything. Run this first."
                )
            ),
        ] = False,
        versionId: VersionIdGuard = None,
    ) -> dict:
        """Repoint a database-backed record type at a different table or view.

        Reconciles every field with the new table's columns and returns a report of what it
        did: fieldsRemapped, fieldsAdded, typesChanged, typesRetained, recordIdChanged,
        columnsIgnored, customFieldsCarriedOver.

        A source change NEVER drops a field. If any field has no column in the target, the
        call fails naming each one and its current column. To move to a table that lacks some
        fields, delete those fields first with deleteRecordTypeField — which also drops their
        columns from the table the record type reads today — or give each one a target column
        with fieldMappings.

        A record field name never has to equal its column name. Left alone, each field is
        matched to a column by: an explicit fieldMappings entry, then the column it reads
        today, then the column whose derived field name equals the field's name. Custom
        (expression-backed) fields have no column and carry over untouched.

        A column of the target that no field reads does NOT become a field: it is reported
        under columnsIgnored. Name it in fieldMappings to map it, or pass
        addNewColumnsAsFields=True to take every one of them. The record id column is added
        either way — a record type must have one.

        Changing the source reloads the whole replica, so data is not immediately queryable.
        Run with dryRun=True first to see the reconciliation before committing to it.
        """
        try:
            ckpt = await checkpoint_before_write("Record Type", uuid) if not dryRun else None

            mapping_models = (
                [SourceFieldMapping.from_dict(m.model_dump(exclude_none=True)) for m in fieldMappings]
                if fieldMappings is not None
                else UNSET
            )

            body = ChangeRecordTypeSourceRequest(
                table_name=tableName,
                data_source_name=dataSourceName or UNSET,
                schema=schema or UNSET,
                record_id_column=recordIdColumn or UNSET,
                field_mappings=mapping_models,
                add_new_columns_as_fields=addNewColumnsAsFields,
                dry_run=dryRun,
                version_id=versionId or UNSET,
            )

            resp = await change_record_type_source.asyncio_detailed(uuid=uuid, client=client, body=body)
            result = _safe_to_dict(unwrap_response(resp))

            if dryRun:
                return result

            status_ckpt = await checkpoint_after_write("Record Type", uuid)
            return inject_checkpoint_uuids(result, ckpt, status_ckpt)
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Record Type", "action_type": "DELETE"},
        annotations=ToolAnnotations(
            title="Delete Record Type",
            readOnlyHint=False,
            destructiveHint=True,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def deleteRecordType(uuid: str) -> str:
        """Permanently delete an Appian record type."""
        try:
            resp = await delete_record_type.asyncio_detailed(uuid=uuid, client=client)
            unwrap_delete_response(resp)
            return "Deleted successfully"
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Record Field", "action_type": "GET"},
        annotations=ToolAnnotations(
            title="List Record Type Fields",
            readOnlyHint=True,
            destructiveHint=False,
            idempotentHint=True,
            openWorldHint=False,
        ),
    )
    async def listRecordTypeFields(uuid: str) -> list:
        """List all fields for an Appian record type."""
        try:
            resp = await list_record_type_fields.asyncio_detailed(uuid=uuid, client=client)
            result = unwrap_response(resp)
            return _to_dict(result)
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Record Field", "action_type": "GET"},
        annotations=ToolAnnotations(
            title="Get Record Type Field",
            readOnlyHint=True,
            destructiveHint=False,
            idempotentHint=True,
            openWorldHint=False,
        ),
    )
    async def getRecordTypeField(
        uuid: str,
        field_name: Annotated[
            str,
            Field(description="Name of the record field (the `name` returned by listRecordTypeFields)"),
        ],
    ) -> dict:
        """Get a single field for an Appian record type."""
        try:
            resp = await get_record_type_field.asyncio_detailed(uuid=uuid, field_name=field_name, client=client)
            result = unwrap_response(resp)
            return result if isinstance(result, dict) else _safe_to_dict(result)
        except Exception as e:
            raise tool_error(e) from e

    # Database-backed fields become real table columns, so they are limited to the types
    # Appian's data modeling layer can create — which has no time-of-day type. TIME used to
    # be in this set and was silently created as VARCHAR(255), so "25:00:00" stored and read
    # back verbatim while the response echoed "TIME". FOLDER is absent too: Appian has no
    # record field type for folders, so the plugin refuses it.
    VALID_FIELD_TYPES = {
        "TEXT",
        "NUMBER",
        "INTEGER",
        "DECIMAL",
        "DATE",
        "DATETIME",
        "BOOLEAN",
        "USER",
        "GROUP",
        "DOCUMENT",
        "EXTRA_LONG_TEXT",
    }

    # Custom fields are expression-backed with no table column, so the data modeling type
    # list does not constrain them and TIME is a genuine Time field here. EXTRA_LONG_TEXT
    # goes the other way: it is a column storage choice a computed field has no say in.
    CUSTOM_FIELD_VALID_TYPES = (VALID_FIELD_TYPES - {"EXTRA_LONG_TEXT"}) | {"TIME"}

    @mcp.tool(
        meta={"object_type": "Record Field", "action_type": "UPDATE"},
        annotations=ToolAnnotations(
            title="Add Record Type Field",
            readOnlyHint=False,
            destructiveHint=False,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def addRecordTypeField(
        uuid: str,
        fieldName: str,
        fieldType: Annotated[
            str,
            Field(
                description=(
                    "The field data type. Valid values: TEXT, NUMBER, INTEGER, DECIMAL, "
                    "DATE, DATETIME, BOOLEAN, USER, GROUP, DOCUMENT, EXTRA_LONG_TEXT. "
                    "There is no TIME: this field becomes a real table column and Appian's "
                    "data modeling layer has no time-of-day type. Use DATETIME, or TEXT for a "
                    "free-form string. TIME is available on custom fields, which have no column."
                )
            ),
        ],
        sourceFieldName: Annotated[
            str,
            Field(description="Backing store field/column name (defaults to toSnakeCase(fieldName))"),
        ] = None,
        displayName: str | None = None,
        description: str | None = None,
        isPrimaryKey: bool | None = None,
        isUnique: bool | None = None,
        length: Annotated[
            int | None,
            Field(
                description="Column length for TEXT fields. Set to 4000 to create a Long Text field (for descriptions, notes, comments). Omit for Short Text (255 characters)."
            ),
        ] = None,
        updateTable: Annotated[
            bool,
            Field(
                description=(
                    "When true, Appian ALTERs the database table to add the column "
                    "(mirrors the 'Update Table' checkbox in Appian Designer). "
                    "When false, returns an error — non-CDM operations are not yet supported."
                )
            ),
        ] = True,
        versionId: VersionIdGuard = None,
    ) -> dict:
        """Add a field to an Appian record type. For CDM-backed record types, creates the corresponding database column.

        Returns the created field including isUnique, sourceFieldName, and sourceFieldType (the concrete DB column type).
        """
        try:
            normalized_field_type = fieldType.strip().upper()
            if normalized_field_type not in VALID_FIELD_TYPES:
                raise ValidationError(
                    f"Invalid fieldType: '{fieldType}'. Valid values are: {', '.join(sorted(VALID_FIELD_TYPES))}"
                )

            field_type_enum = AddRecordTypeFieldRequestFieldType(normalized_field_type)

            body = AddRecordTypeFieldRequest(
                version_id=versionId or UNSET,
                field_name=fieldName,
                field_type=field_type_enum,
                source_field_name=sourceFieldName or UNSET,
                display_name=displayName or UNSET,
                description=description or UNSET,
                is_primary_key=isPrimaryKey if isPrimaryKey is not None else UNSET,
                is_unique=isUnique if isUnique is not None else UNSET,
                length=length if length is not None else UNSET,
                update_table=updateTable,
            )
            ckpt = await checkpoint_before_write("Record Type", uuid)
            previous_version_id = await _get_version_id(uuid, client)
            resp = await add_record_type_field.asyncio_detailed(uuid=uuid, client=client, body=body)
            result = _safe_to_dict(unwrap_response(resp))
            result["previousVersionId"] = previous_version_id
            status_ckpt = await checkpoint_after_write("Record Type", uuid)
            return inject_checkpoint_uuids(result, ckpt, status_ckpt)
        except ValidationError as ve:
            raise ToolError(str(ve)) from ve
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Record Field", "action_type": "UPDATE"},
        annotations=ToolAnnotations(
            title="Update Record Type Field",
            readOnlyHint=False,
            destructiveHint=False,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def updateRecordTypeField(
        uuid: str,
        fieldUuid: Annotated[str, Field(description="Field UUID (from listRecordTypeFields)")],
        fieldName: str | None = None,
        fieldType: Annotated[
            str,
            Field(
                description=(
                    "The field data type. Valid values: TEXT, NUMBER, INTEGER, DECIMAL, "
                    "DATE, DATETIME, BOOLEAN, USER, GROUP, DOCUMENT, EXTRA_LONG_TEXT. "
                    "There is no TIME: this field is a real table column and Appian's data "
                    "modeling layer has no time-of-day type. "
                    "Type changes on existing fields are restricted to these interchangeable groups: "
                    "[TEXT, USER, EXTRA_LONG_TEXT], [INTEGER, GROUP, DOCUMENT]. "
                    "BOOLEAN, DATE, DATETIME, DECIMAL, and NUMBER do not support type changes."
                )
            ),
        ] = None,
        sourceFieldName: Annotated[
            str,
            Field(description="Backing store field/column name"),
        ] = None,
        displayName: str | None = None,
        description: str | None = None,
        isPrimaryKey: bool | None = None,
        isUnique: bool | None = None,
        length: Annotated[
            int | None,
            Field(
                description=(
                    "Column length for a TEXT field. Appian cannot widen an existing column, so a "
                    "length different from the column's is refused; a length equal to it corrects "
                    "the field's reported width. For longer text, add a new field with the length "
                    "you need (addRecordTypeField)."
                )
            ),
        ] = None,
        updateTable: Annotated[
            bool,
            Field(
                description=(
                    "When true, applies the change to the backing database "
                    "(mirrors the 'Update Table' checkbox in Appian Designer). "
                    "When false, returns an error — non-CDM operations are not yet supported."
                )
            ),
        ] = True,
        versionId: VersionIdGuard = None,
    ) -> dict:
        """Update a field on an Appian record type. Only provided fields are changed.

        Returns the updated field including isUnique, sourceFieldName, and sourceFieldType (the concrete DB column type).

        Note: On platforms prior to 26.7, DB-specific type conversions (e.g. INTEGER↔BOOLEAN on SQL Server)
        are not available. Only the default interchangeable groups are allowed.
        """
        try:
            field_type_enum = UNSET
            if fieldType is not None:
                normalized_field_type = fieldType.strip().upper()
                if normalized_field_type not in VALID_FIELD_TYPES:
                    raise ValidationError(
                        f"Invalid fieldType: '{fieldType}'. Valid values are: {', '.join(sorted(VALID_FIELD_TYPES))}"
                    )
                field_type_enum = UpdateRecordTypeFieldRequestFieldType(normalized_field_type)

            body = UpdateRecordTypeFieldRequest(
                version_id=versionId or UNSET,
                field_name=fieldName or UNSET,
                field_type=field_type_enum,
                source_field_name=sourceFieldName or UNSET,
                display_name=displayName or UNSET,
                description=description or UNSET,
                is_primary_key=isPrimaryKey if isPrimaryKey is not None else UNSET,
                is_unique=isUnique if isUnique is not None else UNSET,
                length=length if length is not None else UNSET,
                update_table=updateTable,
            )
            ckpt = await checkpoint_before_write("Record Type", uuid)
            previous_version_id = versionId or await _get_version_id(uuid, client)
            resp = await update_record_type_field.asyncio_detailed(
                uuid=uuid, field_uuid=fieldUuid, client=client, body=body
            )
            result = _safe_to_dict(unwrap_response(resp))
            result["previousVersionId"] = previous_version_id
            status_ckpt = await checkpoint_after_write("Record Type", uuid)
            return inject_checkpoint_uuids(result, ckpt, status_ckpt)
        except ValidationError as ve:
            raise ToolError(str(ve)) from ve
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Record Field", "action_type": "DELETE"},
        annotations=ToolAnnotations(
            title="Delete Record Type Field",
            readOnlyHint=False,
            destructiveHint=True,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def deleteRecordTypeField(
        uuid: str,
        fieldUuid: Annotated[str, Field(description="Field UUID (from listRecordTypeFields)")],
        updateTable: Annotated[
            bool,
            Field(
                description=(
                    "When true, Appian ALTERs the database table to drop the column "
                    "(mirrors the 'Update Table' checkbox in Appian Designer). "
                    "When false, returns an error — non-CDM operations are not yet supported."
                )
            ),
        ] = True,
    ) -> dict:
        """Delete a field from an Appian record type. For CDM-backed record types, drops the database column (destructive). Other source types only unmap the field. Primary key fields cannot be deleted."""
        try:
            ckpt = await checkpoint_before_write("Record Type", uuid)
            body = DeleteRecordTypeFieldRequest(
                update_table=updateTable,
            )
            resp = await delete_record_type_field.asyncio_detailed(
                uuid=uuid, field_uuid=fieldUuid, client=client, body=body
            )
            if resp.status_code.value == 204:
                return inject_checkpoint_uuid({"deleted": True, "uuid": uuid}, ckpt)
            unwrap_response(resp)
            return inject_checkpoint_uuid({"deleted": True, "uuid": uuid}, ckpt)
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Record Field", "action_type": "CREATE"},
        annotations=ToolAnnotations(
            title="Add Custom Record Field",
            readOnlyHint=False,
            destructiveHint=False,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def addCustomRecordField(
        uuid: str,
        fieldName: str,
        expression: Annotated[
            str,
            Field(
                description=(
                    "SAIL expression that computes the field value. Syntax depends on calculationType:\n"
                    "SYNC_TIME: Use rv!record['recordType!{uuid}RecordName.fields.{fieldUuid}fieldName']. "
                    "Single quotes and {uuid} wrappers are required (same format as titleExpression). "
                    "Use standard functions (concat, a!defaultValue, a!match, arithmetic). "
                    "Do NOT use a!customField*() functions or related record references.\n"
                    "REAL_TIME: Use 'recordType!{rtUuid}RecordName.fields.{fieldUuid}fieldName' or "
                    "'recordType!{rtUuid}RecordName.relationships.{relUuid}relName.fields.{fieldUuid}fieldName'. "
                    "Single quotes and {uuid} wrappers are required. "
                    "MUST include at least one a!customField*() function "
                    "(a!customFieldConcat, a!customFieldMatch, a!customFieldDateDiff, "
                    "a!customFieldSum, a!customFieldSubtract, a!customFieldMultiply, "
                    "a!customFieldDivide, a!customFieldDefaultValue, a!customFieldCondition, "
                    "a!customFieldLogicalExpression). Do NOT use rv!record[...]."
                )
            ),
        ],
        fieldType: Annotated[
            str,
            Field(
                description=(
                    "The return type of the expression. Valid values: TEXT, NUMBER, INTEGER, "
                    "DECIMAL, DATE, DATETIME, TIME, BOOLEAN, USER, GROUP, DOCUMENT."
                )
            ),
        ],
        calculationType: Annotated[
            str,
            Field(
                description=(
                    "When the expression is evaluated.\n"
                    "REAL_TIME: Evaluated on every query. Use for related record fields, "
                    "today(), constants, aggregations. Must use a!customField*() functions.\n"
                    "SYNC_TIME: Evaluated on data sync. Use for base-record-only static "
                    "transformations (concat, grouping, arithmetic). Uses rv!record[...] syntax."
                )
            ),
        ] = "REAL_TIME",
        displayName: str | None = None,
        description: str | None = None,
        versionId: Annotated[
            str | None,
            Field(
                description=(
                    "Concurrency token. Pass the versionId read from getRecordType: the "
                    "write is refused with 409 if the record type changed in the meantime. "
                    "If omitted, the write proceeds against whatever the record type is now, "
                    "with no concurrency check."
                )
            ),
        ] = None,
    ) -> dict:
        """Add a custom (calculated/expression-based) field to a record type. Custom fields are not backed by database columns. SYNC_TIME fields use rv!record[...] with standard functions. REAL_TIME fields use 'recordType!{uuid}X.fields.{uuid}y' with a!customField*() functions. Max 40 custom fields per record type."""
        try:
            from lcp_api_plugin_client.api.record_types import add_custom_record_field
            from lcp_api_plugin_client.models.add_custom_record_field_request import (
                AddCustomRecordFieldRequest,
            )
            from lcp_api_plugin_client.models.add_custom_record_field_request_calculation_type import (
                AddCustomRecordFieldRequestCalculationType,
            )
            from lcp_api_plugin_client.models.add_custom_record_field_request_field_type import (
                AddCustomRecordFieldRequestFieldType,
            )

            normalized_calc = calculationType.strip().upper()
            if normalized_calc not in ("REAL_TIME", "SYNC_TIME"):
                raise ToolError(f"Invalid calculationType: '{calculationType}'. Valid values: REAL_TIME, SYNC_TIME")

            normalized_field_type = fieldType.strip().upper()
            if normalized_field_type not in CUSTOM_FIELD_VALID_TYPES:
                raise ToolError(
                    f"Invalid fieldType: '{fieldType}'. Valid values are: {', '.join(sorted(CUSTOM_FIELD_VALID_TYPES))}"
                )

            fixed_expression = auto_quote_record_type_refs(expression)
            reject_no_uuid_record_refs(fixed_expression)

            body = AddCustomRecordFieldRequest(
                field_name=fieldName,
                expression=fixed_expression,
                field_type=AddCustomRecordFieldRequestFieldType(normalized_field_type),
                calculation_type=AddCustomRecordFieldRequestCalculationType(normalized_calc),
                display_name=displayName or UNSET,
                description=description or UNSET,
                version_id=versionId or UNSET,
            )
            resp = await add_custom_record_field.asyncio_detailed(uuid=uuid, client=client, body=body)
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Record Field", "action_type": "UPDATE"},
        annotations=ToolAnnotations(
            title="Update Custom Record Field",
            readOnlyHint=False,
            destructiveHint=False,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def updateCustomRecordField(
        uuid: str,
        fieldUuid: Annotated[str, Field(description="Custom field UUID (from listRecordTypeFields)")],
        expression: Annotated[
            str | None,
            Field(
                description=(
                    "Updated SAIL expression. Same syntax rules as addCustomRecordField: "
                    "SYNC_TIME uses rv!record[...], REAL_TIME uses a!customField*() functions."
                )
            ),
        ] = None,
        fieldType: Annotated[
            str | None,
            Field(
                description=(
                    "The return type of the expression. Valid values: TEXT, NUMBER, INTEGER, "
                    "DECIMAL, DATE, DATETIME, TIME, BOOLEAN, USER, GROUP, DOCUMENT."
                )
            ),
        ] = None,
        calculationType: Annotated[
            str | None,
            Field(description=("When the expression is evaluated: REAL_TIME or SYNC_TIME.")),
        ] = None,
        fieldName: str | None = None,
        displayName: str | None = None,
        description: str | None = None,
        versionId: Annotated[
            str | None,
            Field(
                description=(
                    "Concurrency token. Pass the versionId read from getRecordType: the "
                    "write is refused with 409 — leaving the field unchanged — if the record "
                    "type changed in the meantime. If omitted, the write proceeds against "
                    "whatever the record type is now, with no concurrency check."
                )
            ),
        ] = None,
    ) -> dict:
        """Update a custom (calculated/expression-based) field on a record type. Only provided fields are changed. Only custom fields can be updated via this endpoint."""
        try:
            from lcp_api_plugin_client.api.record_types import update_custom_record_field
            from lcp_api_plugin_client.models.update_custom_record_field_request import (
                UpdateCustomRecordFieldRequest,
            )
            from lcp_api_plugin_client.models.update_custom_record_field_request_field_type import (
                UpdateCustomRecordFieldRequestFieldType,
            )
            from lcp_api_plugin_client.models.update_custom_record_field_request_calculation_type import (
                UpdateCustomRecordFieldRequestCalculationType,
            )

            body_kwargs = {}
            if versionId is not None:
                body_kwargs["version_id"] = versionId

            if expression is not None:
                fixed = auto_quote_record_type_refs(expression)
                reject_no_uuid_record_refs(fixed)
                body_kwargs["expression"] = fixed

            if fieldType is not None:
                normalized = fieldType.strip().upper()
                if normalized not in CUSTOM_FIELD_VALID_TYPES:
                    raise ToolError(
                        f"Invalid fieldType: '{fieldType}'. Valid values are: {', '.join(sorted(CUSTOM_FIELD_VALID_TYPES))}"
                    )
                body_kwargs["field_type"] = UpdateCustomRecordFieldRequestFieldType(normalized)

            if calculationType is not None:
                normalized_calc = calculationType.strip().upper()
                if normalized_calc not in ("REAL_TIME", "SYNC_TIME"):
                    raise ToolError(f"Invalid calculationType: '{calculationType}'. Valid values: REAL_TIME, SYNC_TIME")
                body_kwargs["calculation_type"] = UpdateCustomRecordFieldRequestCalculationType(normalized_calc)

            if fieldName is not None:
                body_kwargs["field_name"] = fieldName
            if displayName is not None:
                body_kwargs["display_name"] = displayName
            if description is not None:
                body_kwargs["description"] = description

            body = UpdateCustomRecordFieldRequest(**body_kwargs)
            resp = await update_custom_record_field.asyncio_detailed(
                uuid=uuid, field_uuid=fieldUuid, client=client, body=body
            )
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Record Field", "action_type": "DELETE"},
        annotations=ToolAnnotations(
            title="Delete Custom Record Field",
            readOnlyHint=False,
            destructiveHint=True,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def deleteCustomRecordField(
        uuid: str,
        fieldUuid: Annotated[str, Field(description="Custom field UUID (from listRecordTypeFields)")],
        versionId: Annotated[
            str | None,
            Field(
                description=(
                    "Concurrency token. Pass the versionId read from getRecordType: the "
                    "delete is refused with 409 — leaving the field in place — if the record "
                    "type changed in the meantime. If omitted, the delete proceeds against "
                    "whatever the record type is now, with no concurrency check."
                )
            ),
        ] = None,
    ) -> str:
        """Delete a custom (calculated/expression-based) field from a record type. No database column is affected. Only custom fields can be deleted via this endpoint."""
        try:
            from lcp_api_plugin_client.api.record_types import delete_custom_record_field
            from lcp_api_plugin_client.models.delete_custom_record_field_request import (
                DeleteCustomRecordFieldRequest,
            )

            # Send a body only when a token was supplied: the handler skips the
            # concurrency check entirely for an absent or empty body, and an
            # unconditional body would be a behaviour change for every caller.
            body = (
                DeleteCustomRecordFieldRequest(version_id=versionId)
                if versionId
                else UNSET
            )
            resp = await delete_custom_record_field.asyncio_detailed(
                uuid=uuid, field_uuid=fieldUuid, client=client, body=body
            )
            if resp.status_code.value == 204:
                return "Deleted successfully"
            unwrap_response(resp)
            return "Deleted successfully"
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Record Relationship", "action_type": "GET"},
        annotations=ToolAnnotations(
            title="List Record Type Relationships",
            readOnlyHint=True,
            destructiveHint=False,
            idempotentHint=True,
            openWorldHint=False,
        ),
    )
    async def listRecordTypeRelationships(uuid: str) -> list:
        """List all relationships for an Appian record type."""
        try:
            resp = await list_record_type_relationships.asyncio_detailed(uuid=uuid, client=client)
            result = unwrap_response(resp)
            return _to_dict(result)
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Record Relationship", "action_type": "UPDATE"},
        annotations=ToolAnnotations(
            title="Add Record Type Relationship",
            readOnlyHint=False,
            destructiveHint=False,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def addRecordTypeRelationship(
        uuid: str,
        relationships: Annotated[
            list[dict],
            BeforeValidator(_coerce_json_str_to_list),
            Field(
                description=(
                    "Array of relationships to add. Each entry must have: "
                    "relationshipName, sourceRecordTypeFieldUuid (FK field UUID on THIS record type), "
                    "targetRecordTypeFieldUuid (PK field UUID on target — use SYSTEM_RECORD_TYPE_USER_FIELD_username for User), "
                    "targetRecordTypeUuid (target record type UUID — use SYSTEM_RECORD_TYPE_USER for User), "
                    "relationshipType (ONE_TO_MANY | MANY_TO_ONE | ONE_TO_ONE). "
                    "Optional: updateBehavior (CASCADING | NON_CASCADING). When omitted, the Record Type "
                    "Designer default applies: CASCADING for ONE_TO_MANY, and for ONE_TO_ONE when the "
                    "source field is the record ID field; NON_CASCADING otherwise. CASCADING is rejected "
                    "on MANY_TO_ONE."
                )
            ),
        ],
    ) -> dict:
        """Add one or more relationships to an Appian record type.

        Pass an array with one entry per relationship. Both the source and target
        record types must already exist. Use the exact field UUIDs returned from
        record type creation or retrieval responses — never fabricate UUIDs.
        """
        ckpt = await checkpoint_before_write("Record Type", uuid)
        results = []
        previous_version_id = None
        for rel in relationships:
            try:
                rel_type_enum = AddRecordTypeRelationshipRequestRelationshipType(
                    rel["relationshipType"].strip().upper()
                )
                behavior = rel.get("updateBehavior")
                behavior_enum = (
                    _parse_update_behavior(AddRecordTypeRelationshipRequestUpdateBehavior, behavior)
                    if behavior is not None
                    else UNSET
                )
                async with _rt_locks[uuid]:
                    current_version = await _get_version_id(uuid, client)
                    if previous_version_id is None:
                        previous_version_id = current_version
                    body = AddRecordTypeRelationshipRequest(
                        version_id=current_version or UNSET,
                        relationship_name=rel["relationshipName"],
                        source_record_type_field_uuid=rel["sourceRecordTypeFieldUuid"],
                        target_record_type_field_uuid=rel["targetRecordTypeFieldUuid"],
                        target_record_type_uuid=rel["targetRecordTypeUuid"],
                        relationship_type=rel_type_enum,
                        update_behavior=behavior_enum,
                    )
                    resp = await add_record_type_relationship.asyncio_detailed(uuid=uuid, client=client, body=body)
                    result = unwrap_response(resp)
                    rel_dict = result if isinstance(result, dict) else _safe_to_dict(result)
                    results.append(
                        {
                            "relationshipName": rel["relationshipName"],
                            "success": True,
                            **rel_dict,
                        }
                    )
            except Exception as e:
                results.append(
                    {
                        "relationshipName": rel.get("relationshipName", "?"),
                        "error": str(e),
                    }
                )

        if len(results) == 1:
            result = results[0]
            result["previousVersionId"] = previous_version_id
            status_ckpt = await checkpoint_after_write("Record Type", uuid)
            return inject_checkpoint_uuids(result, ckpt, status_ckpt)
        failed = [r for r in results if "error" in r]
        result = {
            "success": len(failed) == 0,
            "relationships": results,
            "errors": failed if failed else None,
        }
        result["previousVersionId"] = previous_version_id
        status_ckpt = await checkpoint_after_write("Record Type", uuid)
        return inject_checkpoint_uuids(result, ckpt, status_ckpt)

    @mcp.tool(
        meta={"object_type": "Record Relationship", "action_type": "UPDATE"},
        annotations=ToolAnnotations(
            title="Update Record Type Relationship",
            readOnlyHint=False,
            destructiveHint=False,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def updateRecordTypeRelationship(
        uuid: str,
        relationshipUuid: Annotated[str, Field(description="Relationship UUID (from listRecordTypeRelationships)")],
        relationshipName: str | None = None,
        sourceRecordTypeFieldUuid: str | None = None,
        targetRecordTypeFieldUuid: str | None = None,
        targetRecordTypeUuid: str | None = None,
        relationshipType: Annotated[
            str,
            Field(description="Type of relationship: ONE_TO_MANY | MANY_TO_ONE | ONE_TO_ONE"),
        ] = None,
        updateBehavior: Annotated[
            str | None,
            Field(
                description=(
                    "CASCADING | NON_CASCADING. When omitted and the relationship type, a join field, or "
                    "the target record type changes, the Record Type Designer default for the new "
                    "relationship applies; otherwise the stored value is kept."
                )
            ),
        ] = None,
        versionId: VersionIdGuard = None,
    ) -> dict:
        """Update a relationship on an Appian record type. Only provided fields are changed."""
        try:
            body = UpdateRecordTypeRelationshipRequest(
                version_id=versionId or UNSET,
                relationship_name=relationshipName or UNSET,
                source_record_type_field_uuid=sourceRecordTypeFieldUuid or UNSET,
                target_record_type_field_uuid=targetRecordTypeFieldUuid or UNSET,
                target_record_type_uuid=targetRecordTypeUuid or UNSET,
                relationship_type=UpdateRecordTypeRelationshipRequestRelationshipType(relationshipType)
                if relationshipType is not None
                else UNSET,
                update_behavior=_parse_update_behavior(
                    UpdateRecordTypeRelationshipRequestUpdateBehavior, updateBehavior
                )
                if updateBehavior is not None
                else UNSET,
            )
            ckpt = await checkpoint_before_write("Record Type", uuid)
            previous_version_id = versionId or await _get_version_id(uuid, client)
            resp = await update_record_type_relationship.asyncio_detailed(
                uuid=uuid, rel_uuid=relationshipUuid, client=client, body=body
            )
            result = _safe_to_dict(unwrap_response(resp))
            result["previousVersionId"] = previous_version_id
            status_ckpt = await checkpoint_after_write("Record Type", uuid)
            return inject_checkpoint_uuids(result, ckpt, status_ckpt)
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Record Relationship", "action_type": "DELETE"},
        annotations=ToolAnnotations(
            title="Delete Record Type Relationship",
            readOnlyHint=False,
            destructiveHint=False,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def deleteRecordTypeRelationship(
        uuid: str,
        relationshipUuid: Annotated[str, Field(description="Relationship UUID (from listRecordTypeRelationships)")],
    ) -> str:
        """Delete a relationship from an Appian record type."""
        try:
            resp = await delete_record_type_relationship.asyncio_detailed(
                uuid=uuid, rel_uuid=relationshipUuid, client=client
            )
            if resp.status_code.value == 204:
                return "Deleted successfully"
            unwrap_response(resp)
            return "Deleted successfully"
        except Exception as e:
            raise tool_error(e) from e

    # --- Record Type Actions ---

    @mcp.tool(
        meta={"object_type": "Record Action", "action_type": "GET"},
        annotations=ToolAnnotations(
            title="List Record Type Actions",
            readOnlyHint=True,
            destructiveHint=False,
            idempotentHint=True,
            openWorldHint=False,
        ),
    )
    async def listRecordTypeActions(uuid: str) -> list:
        """List all record actions configured on an Appian record type. Returns actions with uuid, displayName, processModelUuid, actionType, description, icon, visibilityExpr, dialogWidth, dialogHeight, contextExpr, securityMode, securityRule, titleSource, descriptionSource. Under securityMode RULES the action is governed by the guided Security Rules reported in securityRule and its visibilityExpr is not evaluated. securityRule can be edited and sent back through updateRecordTypeAction; check its unsupportedFilter and unsupportedMembership flags first, since either one means what is reported is not the whole of what is stored and the rule is refused on write. Read titleSource before displaying displayName: displayName is one stored column, and only titleSource says whether it holds the label (STATIC), a SAIL expression the platform evaluates (EXPRESSION), or a value that is never shown because the label is the process model's own name (DERIVED). Both source fields are read-only, and sending displayName through updateRecordTypeAction makes the title STATIC — so updating an EXPRESSION- or DERIVED-titled action's other fields means omitting displayName."""
        try:
            resp = await list_record_type_actions.asyncio_detailed(uuid=uuid, client=client)
            result = unwrap_response(resp)
            return _to_dict(result)
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Record Action", "action_type": "UPDATE"},
        annotations=ToolAnnotations(
            title="Add Record Type Action",
            readOnlyHint=False,
            destructiveHint=False,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def addRecordTypeAction(
        uuid: str,
        displayName: str,
        processModelUuid: Annotated[
            str, Field(description="UUID of the process model the action starts (from listProcessModels)")
        ],
        actionType: Annotated[
            str,
            Field(description="Type of record action: LIST_ACTION (record list) or RELATED_ACTION (record view)"),
        ],
        key: Annotated[
            str,
            Field(
                description="Unique key for referencing this action in SAIL (e.g., recordType!Case.actions.editCase)"
            ),
        ],
        description: str | None = None,
        icon: Annotated[
            str,
            Field(
                description=(
                    "Font Awesome icon hex code for the action button (e.g. 'f015' for home, 'f0e7' for bolt). "
                    "NOT semantic names like 'home' — use the 4-character hex code. Default: 'f0e7'."
                )
            ),
        ] = None,
        visibilityExpr: Annotated[
            str,
            Field(
                description=(
                    "A user can only see a record action if the security expression evaluates "
                    "to true for that user. Omit for the default '=true()' (visible to all)."
                )
            ),
        ] = None,
        dialogWidth: Annotated[
            str,
            Field(
                description='Dialog width: NARROW | MEDIUM | MEDIUM_PLUS | WIDE | EXTRA_WIDE | FIT (default "MEDIUM_PLUS")'
            ),
        ] = None,
        dialogHeight: Annotated[
            str,
            Field(description='Dialog height: AUTO | FIT | SHORT | MEDIUM | TALL | EXTRA_TALL (default "AUTO")'),
        ] = None,
        contextExpr: Annotated[
            str,
            Field(
                description="SAIL expression passing record context to the process model. Only valid for RELATED_ACTION. Use a dictionary to pass record information into the related action. The keys in the dictionary map to the case-sensitive parameter names in the process model."
            ),
        ] = None,
        securityMode: Annotated[
            str,
            Field(
                description=(
                    "The mode the new action is created in. Omit for EXPRESSION, where "
                    "visibilityExpr decides who sees it. RULES creates it with the guided "
                    "Security Rules in securityRule instead, and stores no visibilityExpr — "
                    "RULES mode does not evaluate one. RULES requires securityRule in the "
                    "same call, because a rule-less config admits nobody."
                )
            ),
        ] = None,
        securityRule: Annotated[
            UiSecurityRuleInput | None,
            Field(
                description=(
                    "The action's guided Security Rules configuration. Requires securityMode "
                    "RULES — without it the new action is in EXPRESSION mode and the rule "
                    "would be stored where nothing reads it. Cannot be combined with "
                    "visibilityExpr. A LIST_ACTION's rule cannot carry conditions: a list "
                    "action is evaluated with no record instance, so a row condition has no "
                    "row to test. Restrict a list action by groupUuids and/or fieldUuids."
                )
            ),
        ] = None,
        versionId: VersionIdGuard = None,
    ) -> dict:
        """Add a record action to an Appian record type. Returns the created action including server-generated uuid. An action is governed by EITHER visibilityExpr (securityMode EXPRESSION, the default) or securityRule (securityMode RULES) — the mode is named the same way on create as on update."""
        try:
            # Normalize actionType to uppercase with underscores
            normalized = actionType.strip().upper().replace(" ", "_")

            body = CreateRecordActionRequest(
                version_id=versionId or UNSET,
                key=key,
                display_name=displayName,
                process_model_uuid=processModelUuid,
                action_type=CreateRecordActionRequestActionType(normalized),
                description=description if description is not None else UNSET,
                icon=icon if icon is not None else UNSET,
                visibility_expr=_fix_expr(visibilityExpr) if visibilityExpr is not None else UNSET,
                dialog_width=CreateRecordActionRequestDialogWidth(dialogWidth) if dialogWidth is not None else UNSET,
                dialog_height=CreateRecordActionRequestDialogHeight(dialogHeight)
                if dialogHeight is not None
                else UNSET,
                context_expr=_fix_expr(contextExpr) if contextExpr is not None else UNSET,
                security_mode=_security_mode(securityMode),
                security_rule=RecordSecurityRule.from_dict(securityRule.model_dump(exclude_none=True))
                if securityRule is not None
                else UNSET,
            )
            ckpt = await checkpoint_before_write("Record Type", uuid)
            previous_version_id = await _get_version_id(uuid, client)
            resp = await add_record_type_action.asyncio_detailed(uuid=uuid, client=client, body=body)
            result = unwrap_response(resp)
            result = result.to_dict() if hasattr(result, "to_dict") else result
            result["previousVersionId"] = previous_version_id
            status_ckpt = await checkpoint_after_write("Record Type", uuid)
            return inject_checkpoint_uuids(result, ckpt, status_ckpt)
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Record Action", "action_type": "UPDATE"},
        annotations=ToolAnnotations(
            title="Update Record Type Action",
            readOnlyHint=False,
            destructiveHint=False,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def updateRecordTypeAction(
        uuid: str,
        actionUuid: Annotated[str, Field(description="Record action UUID (from listRecordTypeActions)")],
        displayName: Annotated[
            str,
            Field(
                description=(
                    "The action's title, stored as a static label. Sending it sets titleSource "
                    "to STATIC, so on an action whose titleSource is EXPRESSION or DERIVED this "
                    "converts the title rather than editing it — the expression, or the link to "
                    "the process model's name, is gone. Omit it to leave the title alone."
                )
            ),
        ] = None,
        processModelUuid: Annotated[
            str | None,
            Field(description="UUID of the process model the action starts (from listProcessModels)"),
        ] = None,
        key: Annotated[
            str,
            Field(
                description="Unique key for referencing this action in SAIL (e.g., recordType!Case.actions.editCase)"
            ),
        ] = None,
        description: str | None = None,
        icon: Annotated[
            str,
            Field(
                description=(
                    "Font Awesome icon hex code (e.g. 'f015' for home, 'f0e7' for bolt). "
                    "NOT semantic names like 'home' — use the 4-character hex code."
                )
            ),
        ] = None,
        visibilityExpr: Annotated[
            str,
            Field(
                description=(
                    "A user can only see a record action if the security expression evaluates "
                    "to true for that user. Omit to preserve the current value."
                )
            ),
        ] = None,
        dialogWidth: Annotated[
            str,
            Field(
                description='Dialog width: NARROW | MEDIUM | MEDIUM_PLUS | WIDE | EXTRA_WIDE | FIT (default "MEDIUM_PLUS")'
            ),
        ] = None,
        dialogHeight: Annotated[
            str,
            Field(description='Dialog height: AUTO | FIT | SHORT | MEDIUM | TALL | EXTRA_TALL (default "AUTO")'),
        ] = None,
        contextExpr: str | None = None,
        securityMode: Annotated[
            str,
            Field(
                description=(
                    "The mode the action must end up in. EXPRESSION converts it from guided "
                    "Security Rules to a Security Expression, which DELETES its security "
                    "rules and requires visibilityExpr in the same call. RULES converts the "
                    "other way, which CLEARS its visibilityExpr and requires securityRule in "
                    "the same call. Omit to leave the mode alone."
                )
            ),
        ] = None,
        securityRule: Annotated[
            UiSecurityRuleInput | None,
            Field(
                description=(
                    "The action's guided Security Rules configuration, replacing whatever "
                    "rule is stored. Requires securityMode RULES unless the action is "
                    "already in that mode. Cannot be combined with visibilityExpr — an "
                    "action is governed by one or the other. Omit to leave a stored rule "
                    "unchanged; a rule cannot be deleted while staying in RULES mode, "
                    "because a rule-less config admits nobody."
                )
            ),
        ] = None,
        versionId: VersionIdGuard = None,
    ) -> dict:
        """Update a record action by UUID with partial update semantics. Only provided fields are changed. actionType is immutable. An action is governed by EITHER visibilityExpr (securityMode EXPRESSION) or securityRule (securityMode RULES) — check listRecordTypeActions for the stored mode first, and send securityMode to convert."""
        try:
            body = UpdateRecordActionRequest(
                version_id=versionId or UNSET,
                key=key or UNSET,
                display_name=displayName or UNSET,
                process_model_uuid=processModelUuid or UNSET,
                description=description if description is not None else UNSET,
                icon=icon if icon is not None else UNSET,
                visibility_expr=_fix_expr(visibilityExpr) if visibilityExpr is not None else UNSET,
                dialog_width=UpdateRecordActionRequestDialogWidth(dialogWidth) if dialogWidth is not None else UNSET,
                dialog_height=UpdateRecordActionRequestDialogHeight(dialogHeight)
                if dialogHeight is not None
                else UNSET,
                context_expr=_fix_expr(contextExpr) if contextExpr is not None else UNSET,
                security_mode=_security_mode(securityMode),
                security_rule=RecordSecurityRule.from_dict(securityRule.model_dump(exclude_none=True))
                if securityRule is not None
                else UNSET,
            )
            ckpt = await checkpoint_before_write("Record Type", uuid)
            previous_version_id = versionId or await _get_version_id(uuid, client)
            resp = await update_record_type_action.asyncio_detailed(
                uuid=uuid,
                action_uuid=actionUuid,
                client=client,
                body=body,
            )
            result = unwrap_response(resp)
            result = result.to_dict() if hasattr(result, "to_dict") else result
            result["previousVersionId"] = previous_version_id
            status_ckpt = await checkpoint_after_write("Record Type", uuid)
            return inject_checkpoint_uuids(result, ckpt, status_ckpt)
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Record Action", "action_type": "DELETE"},
        annotations=ToolAnnotations(
            title="Delete Record Type Action",
            readOnlyHint=False,
            destructiveHint=False,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def deleteRecordTypeAction(
        uuid: str,
        actionUuid: Annotated[str, Field(description="Record action UUID (from listRecordTypeActions)")],
    ) -> str:
        """Delete a record action by UUID from an Appian record type."""
        try:
            resp = await delete_record_type_action.asyncio_detailed(
                uuid=uuid,
                action_uuid=actionUuid,
                client=client,
            )
            if resp.status_code.value == 204:
                return "Deleted successfully"
            unwrap_response(resp)
            return "Deleted successfully"
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Record View", "action_type": "GET"},
        annotations=ToolAnnotations(
            title="List Record Type Views",
            readOnlyHint=True,
            destructiveHint=False,
            idempotentHint=True,
            openWorldHint=False,
        ),
    )
    async def listRecordTypeViews(uuid: str) -> list[dict]:
        """List all views (detail view tabs) for an Appian record type. Each view reports securityMode: under RULES the view is governed by the guided Security Rules reported in securityRule and its visibilityExpr is not evaluated, so read securityMode before acting on visibilityExpr. securityRule can be edited and sent back through updateRecordTypeView; check its unsupportedFilter and unsupportedMembership flags first, since either one means what is reported is not the whole of what is stored and the rule is refused on write. Each view also reports its header banner in header, which is read-only — headerType names the kind and only that kind's config is populated, so cardConfig or billboardConfig being null means "not applicable to this type". header itself being null means the view stores no header config — Appian renders that as STANDARD, so do not read it as a header that failed to load."""
        try:
            resp = await list_record_type_views.asyncio_detailed(uuid=uuid, client=client)
            return [item.to_dict() for item in unwrap_response(resp)]
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Record View", "action_type": "UPDATE"},
        annotations=ToolAnnotations(
            title="Add Record Type View",
            readOnlyHint=False,
            destructiveHint=False,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def addRecordTypeView(
        uuid: str,
        nameExpression: Annotated[
            str,
            Field(
                description=(
                    "SAIL expression for the view tab name. MUST start with '='. "
                    "For static text use ='\"My View\"'. For dynamic use =rv!record['field']."
                )
            ),
        ],
        interfaceExpression: Annotated[
            str,
            Field(
                description=(
                    "SAIL expression that renders the view. Typically a rule! call, "
                    "e.g. rule!MyView(record: rv!record). Available variables: rv!identifier, rv!record."
                )
            ),
        ],
        visibilityExpression: Annotated[
            str,
            Field(
                description=(
                    "A user can only see a record view if the security expression evaluates "
                    "to true for that user. Omit for the default '=true()' (visible to all). "
                    "The default view (summary) is always visible to all."
                )
            ),
        ] = None,
        relatedActionShortcuts: Annotated[
            list[str] | None,
            Field(
                description=("Related action UUIDs to show as shortcut buttons. Get UUIDs from listRecordTypeActions.")
            ),
        ] = None,
        launchType: Annotated[
            str,
            Field(description=("How shortcuts open: SAME_TAB (default), NEW_TAB, or DIALOG.")),
        ] = None,
        securityMode: Annotated[
            str,
            Field(
                description=(
                    "The mode the new view is created in. Omit for EXPRESSION, where "
                    "visibilityExpression decides who sees it. RULES creates it with the "
                    "guided Security Rules in securityRule instead, and stores no visibility "
                    "expression — RULES mode does not evaluate one. RULES requires "
                    "securityRule in the same call, because a rule-less config admits nobody. "
                    "RULES is refused for a record type's FIRST view, which always becomes the "
                    "summary view: the designer configures no security on that view at all — no "
                    "rule, no expression, and no way to edit either — while the runtime enforces "
                    "whatever is stored. Restrict the record with the record type's securityRules "
                    "instead, or add the restricted content as a later view."
                )
            ),
        ] = None,
        securityRule: Annotated[
            UiSecurityRuleInput | None,
            Field(
                description=(
                    "The view's guided Security Rules configuration. Requires securityMode "
                    "RULES — without it the new view is in EXPRESSION mode and the rule would "
                    "be stored where nothing reads it. Cannot be combined with "
                    "visibilityExpression."
                )
            ),
        ] = None,
        versionId: VersionIdGuard = None,
    ) -> dict:
        """Add a custom view (tab) to a record type. The first view added becomes the Summary view (urlStub "summary"); subsequent views get auto-generated urlStubs. All expression parameters accept SAIL expressions. Available variables: `rv!identifier` (record ID), `rv!record` (full record), `loggedInUser()`. For static values, use quoted strings (e.g. `'"Order Details"'`). A view is governed by EITHER visibilityExpression (securityMode EXPRESSION, the default) or securityRule (securityMode RULES) — the mode is named the same way on create as on update. The Summary view carries no security of its own — the designer configures neither a rule nor an expression there — so creating a record type's first view in RULES mode is refused, and its visibilityExpression may only say "always visible"."""
        try:
            body = CreateRecordViewRequest(
                version_id=versionId or UNSET,
                name_expr=_ensure_label_quoted(nameExpression),
                ui_expr=_fix_expr(interfaceExpression),
                visibility_expr=_fix_expr(visibilityExpression) if visibilityExpression is not None else UNSET,
                related_action_shortcuts=relatedActionShortcuts if relatedActionShortcuts is not None else UNSET,
                launch_type=CreateRecordViewRequestLaunchType(launchType) if launchType is not None else UNSET,
                security_mode=_security_mode(securityMode),
                security_rule=RecordSecurityRule.from_dict(securityRule.model_dump(exclude_none=True))
                if securityRule is not None
                else UNSET,
            )
            ckpt = await checkpoint_before_write("Record Type", uuid)
            previous_version_id = await _get_version_id(uuid, client)
            resp = await add_record_type_view.asyncio_detailed(uuid=uuid, client=client, body=body)
            result = unwrap_response(resp).to_dict()
            result["previousVersionId"] = previous_version_id
            status_ckpt = await checkpoint_after_write("Record Type", uuid)
            return inject_checkpoint_uuids(result, ckpt, status_ckpt)
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Record View", "action_type": "UPDATE"},
        annotations=ToolAnnotations(
            title="Update Record Type View",
            readOnlyHint=False,
            destructiveHint=False,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def updateRecordTypeView(
        uuid: str,
        urlStub: Annotated[str, Field(description="View urlStub (from listRecordTypeViews)")],
        nameExpression: Annotated[
            str | None,
            Field(
                description=(
                    "SAIL expression for the view tab name. MUST start with '='. "
                    "For static text use ='\"My View\"'. Omit to preserve current value."
                )
            ),
        ] = None,
        interfaceExpression: Annotated[
            str | None,
            Field(
                description=(
                    "SAIL expression that renders the view. Typically a rule! call, "
                    "e.g. rule!MyView(record: rv!record). Omit to preserve current value."
                )
            ),
        ] = None,
        visibilityExpression: Annotated[
            str,
            Field(
                description=(
                    "A user can only see a record view if the security expression evaluates "
                    "to true for that user. Omit to preserve the current value. "
                    "The default view (summary) is always visible to all."
                )
            ),
        ] = None,
        relatedActionShortcuts: Annotated[
            list[str] | None,
            Field(description=("Related action UUIDs to show as shortcut buttons. Empty list clears all.")),
        ] = None,
        launchType: Annotated[
            str,
            Field(description=("How shortcuts open: SAME_TAB, NEW_TAB, or DIALOG.")),
        ] = None,
        securityMode: Annotated[
            str,
            Field(
                description=(
                    "The mode the view must end up in. EXPRESSION converts it from guided "
                    "Security Rules to a Security Expression, which DELETES its security "
                    "rules and requires visibilityExpression in the same call. RULES "
                    "converts the other way, which CLEARS its visibilityExpr and requires "
                    "securityRule in the same call. Omit to leave the mode alone. RULES is "
                    'refused for the summary view (urlStub "summary"), where the designer '
                    "configures no security at all — no rule, no expression, and no way to "
                    "edit either — while the runtime enforces whatever is stored. Converting "
                    'a summary view TO EXPRESSION with visibilityExpression "=true()" repairs '
                    "one that is already in RULES mode."
                )
            ),
        ] = None,
        securityRule: Annotated[
            UiSecurityRuleInput | None,
            Field(
                description=(
                    "The view's guided Security Rules configuration, replacing whatever "
                    "rule is stored. Requires securityMode RULES unless the view is already "
                    "in that mode. Cannot be combined with visibilityExpression — a view is "
                    "governed by one or the other. Omit to leave a stored rule unchanged; a "
                    "rule cannot be deleted while staying in RULES mode, because a "
                    "rule-less config admits nobody."
                )
            ),
        ] = None,
        versionId: VersionIdGuard = None,
    ) -> dict:
        """Update fields on an existing view. Only provided fields are changed; omitted fields are preserved. A view is governed by EITHER visibilityExpression (securityMode EXPRESSION) or securityRule (securityMode RULES) — check listRecordTypeViews for the stored mode first, and send securityMode to convert. The Summary view is the exception in both modes: a rule there is refused, and so is a visibilityExpression that restricts anyone — the designer configures no security on that view at all, while the runtime enforces whatever is stored. Converting it to EXPRESSION with "=true()" repairs one already in RULES mode."""
        try:
            body = UpdateRecordViewRequest(
                version_id=versionId or UNSET,
                name_expr=_ensure_label_quoted(nameExpression) if nameExpression is not None else UNSET,
                ui_expr=_fix_expr(interfaceExpression) if interfaceExpression is not None else UNSET,
                visibility_expr=_fix_expr(visibilityExpression) if visibilityExpression is not None else UNSET,
                related_action_shortcuts=relatedActionShortcuts if relatedActionShortcuts is not None else UNSET,
                launch_type=UpdateRecordViewRequestLaunchType(launchType) if launchType is not None else UNSET,
                security_mode=_security_mode(securityMode),
                security_rule=RecordSecurityRule.from_dict(securityRule.model_dump(exclude_none=True))
                if securityRule is not None
                else UNSET,
            )
            ckpt = await checkpoint_before_write("Record Type", uuid)
            previous_version_id = versionId or await _get_version_id(uuid, client)
            resp = await update_record_type_view.asyncio_detailed(uuid=uuid, url_stub=urlStub, client=client, body=body)
            result = unwrap_response(resp).to_dict()
            result["previousVersionId"] = previous_version_id
            status_ckpt = await checkpoint_after_write("Record Type", uuid)
            return inject_checkpoint_uuids(result, ckpt, status_ckpt)
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Record View", "action_type": "DELETE"},
        annotations=ToolAnnotations(
            title="Delete Record Type View",
            readOnlyHint=False,
            destructiveHint=False,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def deleteRecordTypeView(
        uuid: str,
        urlStub: Annotated[str, Field(description="View urlStub (from listRecordTypeViews)")],
    ) -> str:
        """Permanently delete a view from a record type. The Summary view cannot be deleted."""
        try:
            resp = await delete_record_type_view.asyncio_detailed(uuid=uuid, url_stub=urlStub, client=client)
            if resp.status_code.value == 204:
                return "Deleted successfully"
            unwrap_response(resp)
            return "Deleted successfully"
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Record View", "action_type": "UPDATE"},
        annotations=ToolAnnotations(
            title="Reorder Record Type Views",
            readOnlyHint=False,
            destructiveHint=False,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def reorderRecordTypeViews(
        uuid: str,
        urlStubs: Annotated[
            list[str],
            Field(
                description=(
                    "Ordered list of all view urlStubs representing desired tab order. "
                    "Must include all existing urlStubs. Summary is always pinned first."
                )
            ),
        ],
        versionId: VersionIdGuard = None,
    ) -> list[dict]:
        """Reorder views on a record type. All existing urlStubs must be included."""
        try:
            body = ReorderRecordViewsRequest(version_id=versionId or UNSET, url_stubs=urlStubs)
            resp = await reorder_record_type_views.asyncio_detailed(uuid=uuid, client=client, body=body)
            return [item.to_dict() for item in unwrap_response(resp)]
        except Exception as e:
            raise tool_error(e) from e

    # --- Record Events ---

    @mcp.tool(
        meta={"object_type": "Record Events", "action_type": "UPDATE"},
        annotations=ToolAnnotations(
            title="Configure Record Events",
            readOnlyHint=False,
            destructiveHint=False,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def configureRecordEvents(
        uuid: str,
        appUuid: Annotated[
            str,
            Field(
                description="Application UUID (see listApplications). Auto-adds created object "
                "to the app and applies the app's default security."
            ),
        ],
        eventTypes: Annotated[
            list[str] | None,
            Field(
                description="Event types representing key moments in the business lifecycle of this "
                "record. Use past-tense verb phrases (e.g. 'Created Order', 'Approved Application', "
                "'Shipped Order'). Avoid generic recurring operations like 'Updated' — focus on "
                "meaningful business activities that ideally occur once per record in a specific order."
            ),
        ] = None,
        versionId: VersionIdGuard = None,
    ) -> dict:
        """Configure record events on an Appian record type (one-time setup).

        Creates four supporting record types (Event History, Event Type Lookup, Reply Thread,
        Subscriber), wires relationships, copies security from the base record type, and persists
        the configuration. Returns 409 if record events are already configured.

        Event types can be managed after initial setup by updating the data in the record type
        identified by eventTypeLookupRecordTypeUuid using the record data tools.

        Returns a RecordEventConfig with: four RT UUIDs (eventHistoryRecordTypeUuid,
        eventTypeLookupRecordTypeUuid, replyThreadRecordTypeUuid, subscriberRecordTypeUuid),
        relationship UUIDs (eventRelationshipUuid, eventTypeRelationshipUuid,
        eventReplyRelationshipUuid, subscriberRelationshipUuid), field UUIDs
        (eventTypeValueFieldUuid, eventUserFieldUuid, eventTimestampFieldUuid,
        eventAutomationIdentifierFieldUuid, eventCommentFieldUuid, eventReplyUserFieldUuid,
        eventReplyCommentFieldUuid, eventReplyTimestampFieldUuid, subscriberUserFieldUuid),
        commentEventTypeId, generateCommonEvents, and eventTypes.
        """
        try:
            body = ConfigureRecordEventsRequest(
                version_id=versionId or UNSET,
                app_uuid=appUuid,
                event_types=eventTypes if eventTypes is not None else UNSET,
            )
            ckpt = await checkpoint_before_write("Record Type", uuid)
            previous_version_id = await _get_version_id(uuid, client)
            resp = await configure_record_events.asyncio_detailed(uuid=uuid, client=client, body=body)
            result = _safe_to_dict(unwrap_response(resp))
            result["previousVersionId"] = previous_version_id
            status_ckpt = await checkpoint_after_write("Record Type", uuid)
            return inject_checkpoint_uuids(result, ckpt, status_ckpt)
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Record Events", "action_type": "GET"},
        annotations=ToolAnnotations(
            title="Get Record Events Config",
            readOnlyHint=True,
            destructiveHint=False,
            idempotentHint=True,
            openWorldHint=False,
        ),
    )
    async def getRecordEventsConfig(uuid: str) -> dict:
        """Get the record event configuration for an Appian record type.

        Returns the full config including: four RT UUIDs, relationship UUIDs
        (eventRelationshipUuid, eventTypeRelationshipUuid, eventReplyRelationshipUuid,
        subscriberRelationshipUuid), field UUIDs (eventTypeValueFieldUuid, eventUserFieldUuid,
        eventTimestampFieldUuid, eventAutomationIdentifierFieldUuid, eventCommentFieldUuid,
        eventReplyUserFieldUuid, eventReplyCommentFieldUuid, eventReplyTimestampFieldUuid,
        subscriberUserFieldUuid), commentEventTypeId, generateCommonEvents, and eventTypes.

        eventTypes distinguishes two answers: an empty list means the event type lookup
        holds no rows, while null means its names could not be read at all (the lookup is
        not visible, the configuration names no field of it, or the query failed). Do not
        report a null as "this record type has no event types".

        Event types can be managed by updating the data in the record type
        identified by eventTypeLookupRecordTypeUuid using the record data tools.
        """
        try:
            resp = await get_record_events_config.asyncio_detailed(uuid=uuid, client=client)
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "User Filter", "action_type": "GET"},
        annotations=ToolAnnotations(
            title="List Record Type User Filters",
            readOnlyHint=True,
            destructiveHint=False,
            idempotentHint=True,
            openWorldHint=False,
        ),
    )
    async def listRecordTypeUserFilters(uuid: str) -> list:
        """List user filters configured on a record type."""
        try:
            resp = await list_record_type_user_filters.asyncio_detailed(uuid=uuid, client=client)
            result = unwrap_response(resp)
            return [_safe_to_dict(r) for r in result] if result else []
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "User Filter", "action_type": "UPDATE"},
        annotations=ToolAnnotations(
            title="Add Record Type User Filter",
            readOnlyHint=False,
            destructiveHint=False,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def addRecordTypeUserFilter(
        uuid: str,
        name: str,
        facetType: Annotated[
            str,
            Field(description="EXPRESSION, LIST_OF_VALUES, or DATE_RANGE"),
        ],
        expression: Annotated[
            str,
            Field(
                description=(
                    "SAIL expression for EXPRESSION filters. "
                    "Use a!recordFilterList() with a!recordFilterListOption() "
                    "or a!recordFilterDateRange()."
                )
            ),
        ] = None,
        labelExpression: Annotated[
            str,
            Field(
                description=(
                    "Display label for the filter. Bare text like "
                    "'Submission Date' is auto-quoted to '\"Submission Date\"'. "
                    "SAIL expressions (containing parentheses, operators, etc.) "
                    "are passed through unchanged."
                )
            ),
        ] = None,
        sourceRef: Annotated[
            str,
            Field(
                description=(
                    "Record field UUID for LIST_OF_VALUES and DATE_RANGE filters. "
                    'For fields on related records: "RELATIONSHIP_UUID/FIELD_UUID".'
                )
            ),
        ] = None,
        visibilityExpression: str | None = None,
        defaultOptionExpression: str | None = None,
        options: list[FacetOptionInput] | None = None,
        startDateExpression: Annotated[
            str,
            Field(description="Default start date expression. Used by DATE_RANGE filters."),
        ] = None,
        endDateExpression: Annotated[
            str,
            Field(description="Default end date expression. Used by DATE_RANGE filters."),
        ] = None,
        allowMultipleSelections: bool = False,
        useRelatedRecordValues: Annotated[
            bool,
            Field(
                description=(
                    "Applies when sourceRef is a related record field or a foreign key field "
                    "that references a related record. Automatically use the values from the "
                    "related record field as the list options."
                )
            ),
        ] = False,
        relatedRecordDisplayField: Annotated[
            str,
            Field(
                description=(
                    "UUID of a Text field on the related record type to use as filter "
                    "option labels. Required when useRelatedRecordValues is true."
                )
            ),
        ] = None,
        relatedRecordSort: Annotated[
            str,
            Field(
                description=(
                    "Sort order for related record filter options: ASCENDING, DESCENDING, "
                    "or UNSORTED. Required when useRelatedRecordValues is true."
                )
            ),
        ] = None,
        versionId: VersionIdGuard = None,
    ) -> dict:
        """Add a user filter to a record type."""
        try:
            labelExpression = _ensure_label_quoted(labelExpression)
            sdk_options = (
                [
                    FacetOption(
                        label_expression=_ensure_label_quoted(o.labelExpression),
                        operator=FacetOptionOperator(o.operator),
                        value=o.value,
                        lower_limit_expression=o.lowerLimitExpression,
                        upper_limit_expression=o.upperLimitExpression,
                    )
                    for o in options
                ]
                if options
                else UNSET
            )
            body = AddUserFilterRequest(
                version_id=versionId or UNSET,
                name=name,
                facet_type=AddUserFilterRequestFacetType(facetType),
                expression=expression if expression is not None else UNSET,
                label_expression=labelExpression if labelExpression is not None else UNSET,
                source_ref=sourceRef if sourceRef is not None else UNSET,
                visibility_expression=visibilityExpression if visibilityExpression is not None else UNSET,
                default_option_expression=defaultOptionExpression if defaultOptionExpression is not None else UNSET,
                options=sdk_options,
                start_date_expression=startDateExpression if startDateExpression is not None else UNSET,
                end_date_expression=endDateExpression if endDateExpression is not None else UNSET,
                allow_multiple_selections=allowMultipleSelections,
                use_related_record_values=useRelatedRecordValues,
                related_record_display_field=relatedRecordDisplayField
                if relatedRecordDisplayField is not None
                else UNSET,
                related_record_sort=AddUserFilterRequestRelatedRecordSort(relatedRecordSort)
                if relatedRecordSort is not None
                else UNSET,
            )
            async with _rt_locks[uuid]:
                ckpt = await checkpoint_before_write("Record Type", uuid)
                previous_version_id = await _get_version_id(uuid, client)
                resp = await add_record_type_user_filter.asyncio_detailed(uuid=uuid, client=client, body=body)
                result = _safe_to_dict(unwrap_response(resp))
                result["previousVersionId"] = previous_version_id
                status_ckpt = await checkpoint_after_write("Record Type", uuid)
                return inject_checkpoint_uuids(result, ckpt, status_ckpt)
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "User Filter", "action_type": "UPDATE"},
        annotations=ToolAnnotations(
            title="Update Record Type User Filter",
            readOnlyHint=False,
            destructiveHint=False,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def updateRecordTypeUserFilter(
        uuid: str,
        filterUuid: Annotated[str, Field(description="User filter UUID (from listRecordTypeUserFilters)")],
        name: str | None = None,
        facetType: Annotated[
            str,
            Field(description="EXPRESSION, LIST_OF_VALUES, or DATE_RANGE"),
        ] = None,
        expression: Annotated[
            str,
            Field(
                description=(
                    "SAIL expression for EXPRESSION filters. "
                    "Use a!recordFilterList() with a!recordFilterListOption() "
                    "or a!recordFilterDateRange()."
                )
            ),
        ] = None,
        labelExpression: Annotated[
            str,
            Field(
                description=(
                    "Display label for the filter. Bare text like "
                    "'Submission Date' is auto-quoted to '\"Submission Date\"'. "
                    "SAIL expressions (containing parentheses, operators, etc.) "
                    "are passed through unchanged."
                )
            ),
        ] = None,
        sourceRef: Annotated[
            str,
            Field(
                description=(
                    "Record field UUID for LIST_OF_VALUES and DATE_RANGE filters. "
                    'For fields on related records: "RELATIONSHIP_UUID/FIELD_UUID".'
                )
            ),
        ] = None,
        visibilityExpression: str | None = None,
        defaultOptionExpression: str | None = None,
        options: list[FacetOptionInput] | None = None,
        startDateExpression: Annotated[
            str,
            Field(description="Default start date expression. Used by DATE_RANGE filters."),
        ] = None,
        endDateExpression: Annotated[
            str,
            Field(description="Default end date expression. Used by DATE_RANGE filters."),
        ] = None,
        orderIndex: int | None = None,
        allowMultipleSelections: bool | None = None,
        useRelatedRecordValues: Annotated[
            bool | None,
            Field(
                description=(
                    "Applies when sourceRef is a related record field or a foreign key field "
                    "that references a related record. Automatically use the values from the "
                    "related record field as the list options."
                )
            ),
        ] = None,
        relatedRecordDisplayField: Annotated[
            str,
            Field(
                description=(
                    "UUID of a Text field on the related record type to use as filter "
                    "option labels. Required when useRelatedRecordValues is true."
                )
            ),
        ] = None,
        relatedRecordSort: Annotated[
            str,
            Field(
                description=(
                    "Sort order for related record filter options: ASCENDING, DESCENDING, "
                    "or UNSORTED. Required when useRelatedRecordValues is true."
                )
            ),
        ] = None,
        versionId: VersionIdGuard = None,
    ) -> dict:
        """Update a user filter on a record type. Only provided fields are changed."""
        try:
            labelExpression = _ensure_label_quoted(labelExpression)
            sdk_options = (
                [
                    FacetOption(
                        label_expression=_ensure_label_quoted(o.labelExpression),
                        operator=FacetOptionOperator(o.operator),
                        value=o.value,
                        lower_limit_expression=o.lowerLimitExpression,
                        upper_limit_expression=o.upperLimitExpression,
                    )
                    for o in options
                ]
                if options is not None
                else UNSET
            )
            body = UpdateUserFilterRequest(
                version_id=versionId or UNSET,
                name=name if name is not None else UNSET,
                facet_type=UpdateUserFilterRequestFacetType(facetType) if facetType is not None else UNSET,
                expression=expression if expression is not None else UNSET,
                label_expression=labelExpression if labelExpression is not None else UNSET,
                source_ref=sourceRef if sourceRef is not None else UNSET,
                visibility_expression=visibilityExpression if visibilityExpression is not None else UNSET,
                default_option_expression=defaultOptionExpression if defaultOptionExpression is not None else UNSET,
                options=sdk_options,
                start_date_expression=startDateExpression if startDateExpression is not None else UNSET,
                end_date_expression=endDateExpression if endDateExpression is not None else UNSET,
                order_index=orderIndex if orderIndex is not None else UNSET,
                allow_multiple_selections=allowMultipleSelections if allowMultipleSelections is not None else UNSET,
                use_related_record_values=useRelatedRecordValues if useRelatedRecordValues is not None else UNSET,
                related_record_display_field=relatedRecordDisplayField
                if relatedRecordDisplayField is not None
                else UNSET,
                related_record_sort=UpdateUserFilterRequestRelatedRecordSort(relatedRecordSort)
                if relatedRecordSort is not None
                else UNSET,
            )
            ckpt = await checkpoint_before_write("Record Type", uuid)
            previous_version_id = versionId or await _get_version_id(uuid, client)
            resp = await update_record_type_user_filter.asyncio_detailed(
                uuid=uuid,
                filter_uuid=filterUuid,
                client=client,
                body=body,
            )
            result = _safe_to_dict(unwrap_response(resp))
            result["previousVersionId"] = previous_version_id
            status_ckpt = await checkpoint_after_write("Record Type", uuid)
            return inject_checkpoint_uuids(result, ckpt, status_ckpt)
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "User Filter", "action_type": "DELETE"},
        annotations=ToolAnnotations(
            title="Delete Record Type User Filter",
            readOnlyHint=False,
            destructiveHint=False,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def deleteRecordTypeUserFilter(
        uuid: str,
        filterUuid: Annotated[str, Field(description="User filter UUID (from listRecordTypeUserFilters)")],
    ) -> str:
        """Remove a user filter from a record type."""
        try:
            resp = await delete_record_type_user_filter.asyncio_detailed(
                uuid=uuid,
                filter_uuid=filterUuid,
                client=client,
            )
            if resp.status_code.value == 204:
                return "Deleted successfully"
            unwrap_response(resp)
            return "Deleted successfully"
        except Exception as e:
            raise tool_error(e) from e
