"""Custom Data Type (CDT) MCP tools.

Every tool here addresses a CDT by its ``typeReference`` — the qualified name — and never
by the numeric type id the responses also carry. That id is a per-version pointer: the
platform deactivates the type and mints a new id on every field mutation, so an id read
from one response is already dead by the next call. The typeReference survives the
rotation, which is what lets a caller add several fields in a row without re-reading
anything in between.
"""

from fastmcp.exceptions import ToolError
from lcp_api_plugin_client.api.applications import list_application_custom_data_types
from lcp_api_plugin_client.api.custom_data_types import (
    add_custom_data_type_field,
    create_custom_data_type,
    delete_custom_data_type,
    delete_custom_data_type_field,
    get_custom_data_type,
    list_custom_data_types,
    update_custom_data_type,
    update_custom_data_type_field,
)
from lcp_api_plugin_client.models.create_custom_data_type_request import (
    CreateCustomDataTypeRequest,
)
from lcp_api_plugin_client.models.custom_data_type_field_request import (
    CustomDataTypeFieldRequest,
)
from lcp_api_plugin_client.models.update_custom_data_type_request import (
    UpdateCustomDataTypeRequest,
)
from lcp_api_plugin_client.types import UNSET
from mcp.types import ToolAnnotations

from . import VersionIdGuard, _safe_to_dict, tool_error, unwrap_response

# Field properties a read reports and no write accepts: the persistence mapping, which this
# API carries forward but cannot author. The server refuses a request that changes one, and
# tolerates one echoed back unchanged — it can compare against the field's current value.
_READ_ONLY_FIELD_KEYS = (
    "columnName",
    "nullable",
    "precision",
    "scale",
    "generatedValue",
    "lob",
    "temporal",
    "jpaAnnotations",
)


def _reject_unwritable_field_keys(fields: list[dict]) -> None:
    """Refuse a read-only field property on a create, where an echo cannot be what it is.

    ``createCustomDataType`` is the one tool here that takes whole field dicts rather than
    named arguments, so it is the one an agent can hand a field read from another CDT. Every
    other tool builds its request from five named parameters and cannot carry these keys at
    all.

    On a create the server's rule is unconditional — there is no existing value to be echoing,
    so stating one of these is always an attempted write — which is why it can be mirrored
    here exactly rather than approximated. Dropping them silently, which is what happened
    before, meant a request naming ``columnName`` got a 201 and a column with a derived name.
    """
    named = sorted({key for f in fields for key in _READ_ONLY_FIELD_KEYS if key in f})
    if named:
        raise ToolError(
            f"These field properties cannot be set on a new CDT: {', '.join(named)}. "
            "Writable field properties are name, type, multiple, primaryKey and length. "
            "The rest describe a persistence mapping this API reports but cannot author — "
            "create the type with the writable properties and edit its mapping in the "
            "Appian Designer."
        )


async def _get_version_id(typeReference: str, client) -> str | None:
    resp = await get_custom_data_type.asyncio_detailed(
        type_reference=typeReference, client=client
    )
    return _safe_to_dict(unwrap_response(resp)).get("versionId")


def register_tools(mcp, client):
    @mcp.tool(
        meta={"object_type": "CustomDataType", "action_type": "GET"},
        annotations=ToolAnnotations(
            title="List Custom Data Types",
            readOnlyHint=True,
            idempotentHint=True,
            openWorldHint=False,
        ),
    )
    async def listCustomDataTypes(
        query: str | None = None,
        limit: int = 50,
        offset: int = 0,
    ) -> dict:
        """List all Custom Data Types (CDTs) in the Appian environment.

        Use listApplicationCustomDataTypes to scope results to a specific application.
        """
        try:
            resp = await list_custom_data_types.asyncio_detailed(
                client=client,
                query=query or UNSET,
                limit=limit,
                offset=offset,
            )
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "CustomDataType", "action_type": "GET"},
        annotations=ToolAnnotations(
            title="List Application Custom Data Types",
            readOnlyHint=True,
            idempotentHint=True,
            openWorldHint=False,
        ),
    )
    async def listApplicationCustomDataTypes(
        appUuid: str,
        query: str | None = None,
        limit: int = 50,
        offset: int = 0,
    ) -> dict:
        """List Custom Data Types (CDTs) associated with a specific application."""
        try:
            resp = await list_application_custom_data_types.asyncio_detailed(
                app_uuid=appUuid,
                client=client,
                query=query or UNSET,
                limit=limit,
                offset=offset,
            )
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "CustomDataType", "action_type": "GET"},
        annotations=ToolAnnotations(
            title="Get Custom Data Type",
            readOnlyHint=True,
            idempotentHint=True,
            openWorldHint=False,
        ),
    )
    async def getCustomDataType(typeReference: str) -> dict:
        """Get a Custom Data Type (CDT) by its qualified name.

        typeReference: the CDT's qualified name, e.g.
          "{urn:com:appian:types:MyApp}OrderItem". Copy it verbatim from the
          typeReference field of a listCustomDataTypes, getCustomDataType, or
          createCustomDataType response rather than assembling it by hand.

        Use listCustomDataTypes or listApplicationCustomDataTypes to find it.

        Each field reports its full database mapping: columnName, nullable,
        precision, scale, generatedValue, lob, temporal, plus a jpaAnnotations
        map holding every annotation, including ones this API cannot write. A
        null there means "not stated", never "defaulted" — Appian applies its own
        default, and reporting it would be indistinguishable from the designer
        having asked for it. Only name, type, multiple, primaryKey and length are
        writable; the rest are preserved across updates but cannot be set here.
        Sending one of them back unchanged is fine — that is how you edit a single
        property of a field — but changing one is refused with a 400 naming it,
        rather than accepted and ignored. Change those in the Appian Designer.

        The top-level persistence section reports the type's @Table. It is what
        the CDT *states*, not the table it ends up in: a CDT that states no table
        is still persisted, with Appian deriving the name, so
        persistence.table.stated == False means "names no table", not "has no
        table". To learn the real table, read the data store that maps this CDT.
        Check persistence.measured first — when False the reading failed and
        nothing about the mapping should be inferred.
        """
        try:
            resp = await get_custom_data_type.asyncio_detailed(
                type_reference=typeReference, client=client
            )
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "CustomDataType", "action_type": "CREATE"},
        annotations=ToolAnnotations(
            title="Create Custom Data Type",
            readOnlyHint=False,
            destructiveHint=False,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def createCustomDataType(
        name: str,
        appUuid: str,
        description: str | None = None,
        fields: list[dict] | None = None,
    ) -> dict:
        """Create a new Custom Data Type (CDT) in Appian.

        The CDT is automatically associated with the specified application.

        Each field in the optional fields list should be a dict with:
        - name (str, required): Field name, e.g. "customerId"
        - type (str, required): Appian type name, e.g. "Text", "Number (Integer)",
          "Boolean", "Date", "Date and Time", "User", "Group", "Document", "Folder",
          or the QName of another CDT e.g. "{urn:com:appian:types:MyApp}Address"
        - multiple (bool, optional): True for list-typed fields. Default: False.
        - primaryKey (bool, optional): True to mark as the primary key. Default: False.
        - length (int, optional): Column length for Text fields. Use 255 for short text
          (default), 4000 for paragraph/long text fields. Ignored for non-Text types.

        Those five keys are the whole writable surface. A field read from an existing CDT
        also carries columnName, nullable, precision, scale, generatedValue, lob, temporal
        and jpaAnnotations; passing one of those here is an error rather than ignored,
        because a new CDT cannot be given a persistence mapping through this API. Copy the
        five keys across, or create the type and edit its mapping in the Appian Designer.

        Fields can also be added after creation using addCustomDataTypeField.
        """
        try:
            field_requests = None
            if fields:
                _reject_unwritable_field_keys(fields)
                field_requests = [
                    CustomDataTypeFieldRequest(
                        name=f["name"],
                        type_=f["type"],
                        multiple=f.get("multiple", False),
                        primary_key=f.get("primaryKey", False),
                        **({} if f.get("length") is None else {"length": f["length"]}),
                    )
                    for f in fields
                ]
            body = CreateCustomDataTypeRequest(
                name=name,
                app_uuid=appUuid,
                description=description or UNSET,
                fields=field_requests or UNSET,
            )
            resp = await create_custom_data_type.asyncio_detailed(
                client=client, body=body
            )
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "CustomDataType", "action_type": "UPDATE"},
        annotations=ToolAnnotations(
            title="Update Custom Data Type",
            readOnlyHint=False,
            destructiveHint=False,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def updateCustomDataType(
        typeReference: str,
        name: str | None = None,
        description: str | None = None,
        isHidden: bool | None = None,
        versionId: VersionIdGuard = None,
    ) -> dict:
        """Update an existing Custom Data Type (CDT).

        typeReference: the CDT's qualified name, e.g.
          "{urn:com:appian:types:MyApp}OrderItem". Copy it verbatim from the
          typeReference field of a listCustomDataTypes, getCustomDataType, or
          createCustomDataType response rather than assembling it by hand.

        To add, update, or remove fields, use addCustomDataTypeField,
        updateCustomDataTypeField, or deleteCustomDataTypeField.

        name: a CDT cannot be renamed, so this may only be the name the CDT already
          has. Its name and namespace form the qualified name that identifies it, so a
          rename would replace the object rather than edit it — the Appian designer
          forbids it too. Any other value returns 400. Omit it unless you are echoing
          back an object you read. To use a different name, create a new CDT and
          migrate anything that references the old one.

        isHidden: set True to hide the CDT from type pickers and the Designer UI,
          False to make it visible again.

        """
        try:
            body = UpdateCustomDataTypeRequest(
                name=name or UNSET,
                description=description if description is not None else UNSET,
                is_hidden=isHidden if isHidden is not None else UNSET,
                version_id=versionId or UNSET,
            )
            previous_version_id = versionId or await _get_version_id(
                typeReference, client
            )
            resp = await update_custom_data_type.asyncio_detailed(
                type_reference=typeReference, client=client, body=body
            )
            result = _safe_to_dict(unwrap_response(resp))
            result["previousVersionId"] = previous_version_id
            return result
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "CustomDataType", "action_type": "DELETE"},
        annotations=ToolAnnotations(
            title="Delete Custom Data Type",
            readOnlyHint=False,
            destructiveHint=True,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def deleteCustomDataType(
        typeReference: str,
        versionId: VersionIdGuard = None,
    ) -> str:
        """Permanently delete a Custom Data Type (CDT).

        typeReference: the CDT's qualified name, e.g.
          "{urn:com:appian:types:MyApp}OrderItem". Copy it verbatim from the
          typeReference field of a listCustomDataTypes, getCustomDataType, or
          createCustomDataType response rather than assembling it by hand.

        Requires system administrator rights. Any other caller is refused with 403,
        whoever created the type and whatever application it belongs to, matching
        Appian Designer, where the delete button for a data type is disabled for
        every non-administrator.

        Deletion is delegated to the platform, which handles referential integrity
        internally.
        """
        try:
            resp = await delete_custom_data_type.asyncio_detailed(
                type_reference=typeReference,
                client=client,
                version_id=versionId or UNSET,
            )
            unwrap_response(resp)
            return "Deleted successfully"
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "CustomDataType", "action_type": "UPDATE"},
        annotations=ToolAnnotations(
            title="Add Custom Data Type Field",
            readOnlyHint=False,
            destructiveHint=False,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def addCustomDataTypeField(
        typeReference: str,
        fieldName: str,
        fieldType: str,
        multiple: bool = False,
        primaryKey: bool = False,
        length: int | None = None,
    ) -> dict:
        """Add a field to an existing Custom Data Type (CDT).

        typeReference: the CDT's qualified name, e.g.
          "{urn:com:appian:types:MyApp}OrderItem". Copy it verbatim from the
          typeReference field of a listCustomDataTypes, getCustomDataType, or
          createCustomDataType response rather than assembling it by hand.

        fieldType: Appian type name or QName of another CDT. Examples:
          "Text", "Number (Integer)", "Boolean", "Date", "Date and Time",
          "User", "Group", "Document", "Folder",
          "{urn:com:appian:types:MyApp}Address"

        length: Column length for Text fields. Use 255 for short text (default),
          4000 for paragraph/long text fields. Ignored for non-Text types.

        Returns the updated CDT with all current fields and a fresh versionId,
        plus dataStoreImpact — the data stores that persist this CDT.

        Read dataStoreImpact before reporting success. Editing a CDT changes a
        schema, so a data store's table can stop matching the type it stores.
        Any entry in invalidDataStores with willAutoUpdate false stays broken
        until someone republishes that data store: name those to the user. If
        measured is false no reading was taken, so say that rather than
        "nothing was affected".
        """
        try:
            body = CustomDataTypeFieldRequest(
                name=fieldName,
                type_=fieldType,
                multiple=multiple,
                primary_key=primaryKey,
                **({} if length is None else {"length": length}),
            )
            resp = await add_custom_data_type_field.asyncio_detailed(
                type_reference=typeReference, client=client, body=body
            )
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "CustomDataType", "action_type": "UPDATE"},
        annotations=ToolAnnotations(
            title="Update Custom Data Type Field",
            readOnlyHint=False,
            destructiveHint=False,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def updateCustomDataTypeField(
        typeReference: str,
        fieldName: str,
        newFieldName: str,
        fieldType: str,
        multiple: bool | None = None,
        primaryKey: bool | None = None,
        length: int | None = None,
    ) -> dict:
        """Update a field on an existing Custom Data Type (CDT).

        typeReference: the CDT's qualified name, e.g.
          "{urn:com:appian:types:MyApp}OrderItem". Copy it verbatim from the
          typeReference field of a listCustomDataTypes, getCustomDataType, or
          createCustomDataType response rather than assembling it by hand.

        The field is identified by fieldName; newFieldName is what it becomes.

        Anything you leave out is left as it is: omit multiple, primaryKey, or
        length and the field keeps its current values, along with any database
        mapping this API cannot express (a @Column name, @GeneratedValue, and so
        on). Pass primaryKey=False to drop a primary key, or length=0 to remove a
        Text field's length limit — only an explicit value changes anything.

        fieldType: Appian type name or QName of another CDT. Examples:
          "Text", "Number (Integer)", "Boolean", "Date", "Date and Time",
          "User", "Group", "Document", "Folder",
          "{urn:com:appian:types:MyApp}Address"

        length: Column length for Text fields. Use 255 for short text, 4000 for
          paragraph/long text fields. Ignored for non-Text types.

        Returns the updated CDT with all current fields and a fresh versionId,
        plus dataStoreImpact — the data stores that persist this CDT.

        Read dataStoreImpact before reporting success. Editing a CDT changes a
        schema, so a data store's table can stop matching the type it stores.
        Any entry in invalidDataStores with willAutoUpdate false stays broken
        until someone republishes that data store: name those to the user. If
        measured is false no reading was taken, so say that rather than
        "nothing was affected".
        """
        try:
            body = CustomDataTypeFieldRequest(
                name=newFieldName,
                type_=fieldType,
                multiple=UNSET if multiple is None else multiple,
                primary_key=UNSET if primaryKey is None else primaryKey,
                **({} if length is None else {"length": length}),
            )
            resp = await update_custom_data_type_field.asyncio_detailed(
                type_reference=typeReference,
                field_name=fieldName,
                client=client,
                body=body,
            )
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "CustomDataType", "action_type": "UPDATE"},
        annotations=ToolAnnotations(
            title="Delete Custom Data Type Field",
            readOnlyHint=False,
            # Drops the field's backing DB column, which version restore cannot undo.
            destructiveHint=True,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def deleteCustomDataTypeField(
        typeReference: str,
        fieldName: str,
    ) -> dict:
        """Remove a field from a Custom Data Type (CDT).

        typeReference: the CDT's qualified name, e.g.
          "{urn:com:appian:types:MyApp}OrderItem". Copy it verbatim from the
          typeReference field of a listCustomDataTypes, getCustomDataType, or
          createCustomDataType response rather than assembling it by hand.

        Returns the updated CDT with the remaining fields and a fresh versionId,
        plus dataStoreImpact — the data stores that persist this CDT.

        Read dataStoreImpact before reporting success. Dropping a field is the
        change most likely to leave a data store's table mismatched. Any entry in
        invalidDataStores with willAutoUpdate false stays broken until someone
        republishes that data store: name those to the user. If measured is false
        no reading was taken, so say that rather than "nothing was affected".
        """
        try:
            resp = await delete_custom_data_type_field.asyncio_detailed(
                type_reference=typeReference, field_name=fieldName, client=client
            )
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e
