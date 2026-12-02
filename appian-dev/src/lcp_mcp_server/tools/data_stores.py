"""Data store MCP tools.

A data store is what makes a Custom Data Type persistent: it maps each CDT onto a table in
a database. A CDT with no data store behind it is a shape with nowhere to put rows, so
creating a CDT and stopping there leaves work half done.

Two things about these tools are worth reading before using them.

**Publishing is not optional, and a failed publish is not a no-op.** Appian's own API saves
the draft, validates and publishes in one step, and it keeps the draft when validation
fails. So a create or update that cannot publish leaves an object behind — these tools
raise on that case rather than returning, because the alternative is an agent reporting
"created" for a store that maps nothing at runtime. The error text carries the draft's uuid
and which of the three validation categories failed.

**A data store has a draft and zero or more published versions, and they can differ.** The
get and the validate default to the latest *published* version, because that is the one the
platform queries through. Pass ``version="draft"`` to see an edit that has not published.
"""

from http import HTTPStatus
from typing import Annotated

from fastmcp.exceptions import ToolError
from lcp_api_plugin_client.api.applications import list_application_data_stores
from lcp_api_plugin_client.api.data_stores import (
    create_data_store,
    delete_data_store,
    get_data_store,
    list_data_stores,
    update_data_store,
    validate_data_store,
)
from lcp_api_plugin_client.models.create_data_store_request import (
    CreateDataStoreRequest,
)
from lcp_api_plugin_client.models.data_store_entity_request import (
    DataStoreEntityRequest,
)
from lcp_api_plugin_client.models.update_data_store_request import (
    UpdateDataStoreRequest,
)
from lcp_api_plugin_client.types import UNSET
from mcp.types import ToolAnnotations
from pydantic import BeforeValidator

from . import (
    _coerce_json_str_to_list,
    _safe_to_dict,
    tool_error,
    unwrap_delete_response,
    unwrap_response,
)
from .models import DataStoreEntityInput

# MCP tool calls can deliver a list argument as a JSON string, so the coercion runs before
# the model validates — the same annotation the typed-input tools use.
EntityList = Annotated[
    list[DataStoreEntityInput], BeforeValidator(_coerce_json_str_to_list)
]


def _entity_requests(entities: list[DataStoreEntityInput]) -> list[DataStoreEntityRequest]:
    """Build the SDK entity beans from the validated inputs."""
    return [
        DataStoreEntityRequest(
            type_reference=e.typeReference,
            name=e.name or UNSET,
        )
        for e in entities
    ]


def _status_of(response) -> int:
    return (
        response.status_code.value
        if isinstance(response.status_code, HTTPStatus)
        else int(response.status_code)
    )


def _unwrap_publish(response, action: str) -> dict:
    """Return a published store, or raise on a 422 that saved a draft it could not publish.

    ``unwrap_response`` raises only for a body the SDK parsed as ``Error``, and a 422 here
    parses as DataStorePublishFailure instead — so it would come back as an ordinary
    result and be reported as a success. That is the one outcome worth refusing: the store
    exists but maps nothing at runtime, and an agent that saw a dict with a uuid in it
    would say the work was done.

    Raising does not lose the detail. The whole failure body goes into the message, which
    is where the draft's uuid and the failing validation category are.
    """
    if _status_of(response) == 422:
        detail = _safe_to_dict(response.parsed)
        if not detail:
            detail = {"error": response.content.decode(errors="replace")[:500]}
        raise ToolError(
            f"The data store was {action} as a draft but could not be published, so it "
            f"maps nothing at runtime. Nothing else has to be created — fix this draft "
            f"with updateDataStore and it publishes. Full response: {detail}"
        )
    return _safe_to_dict(unwrap_response(response))


def register_tools(mcp, client):
    @mcp.tool(
        meta={"object_type": "DataStore", "action_type": "GET"},
        annotations=ToolAnnotations(
            title="List Data Stores",
            readOnlyHint=True,
            idempotentHint=True,
            openWorldHint=False,
        ),
    )
    async def listDataStores(
        query: str | None = None,
        publishedOnly: bool = False,
        limit: int = 50,
        offset: int = 0,
    ) -> dict:
        """List the data stores in the Appian environment.

        Each item reports entityCount rather than the entities themselves. Use
        getDataStore for the custom data types one store maps.

        publishedOnly: omit stores that have never been published. The default False
          includes them, and they are worth seeing — a store with
          numPublishedVersions 0 exists but maps nothing at runtime, which is what a
          create whose publish failed leaves behind.

        Use listApplicationDataStores to scope results to one application.
        """
        try:
            resp = await list_data_stores.asyncio_detailed(
                client=client,
                query=query or UNSET,
                published_only=publishedOnly,
                limit=limit,
                offset=offset,
            )
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "DataStore", "action_type": "GET"},
        annotations=ToolAnnotations(
            title="List Application Data Stores",
            readOnlyHint=True,
            idempotentHint=True,
            openWorldHint=False,
        ),
    )
    async def listApplicationDataStores(
        appUuid: str,
        query: str | None = None,
        limit: int = 50,
        offset: int = 0,
    ) -> dict:
        """List the data stores associated with a specific application.

        A store the application owns but has never published is included, so the count
        matches what the application actually contains.
        """
        try:
            resp = await list_application_data_stores.asyncio_detailed(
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
        meta={"object_type": "DataStore", "action_type": "GET"},
        annotations=ToolAnnotations(
            title="Get Data Store",
            readOnlyHint=True,
            idempotentHint=True,
            openWorldHint=False,
        ),
    )
    async def getDataStore(uuid: str, version: str | None = None) -> dict:
        """Get one data store, with the custom data type each entity maps.

        uuid: from listDataStores or listApplicationDataStores.

        version: omit it for the latest published version — the one Appian queries
          through. Pass "draft" for the unpublished working copy, or a version number
          for a past version. A store that has never been published has no published
          version and answers 409; read it with version="draft".

        Read isModifiedDraft: True means the draft differs from what is published, which
          is what a failed publish leaves, and version="draft" is then worth reading.

        Each entity reports both typeId and typeReference. Pass the typeReference back —
        typeId is a per-version pointer. A typeReference of null means the store points
        at a custom data type that no longer exists: a broken mapping, not a read
        failure.

        To learn the real table behind a custom data type, read the data store that maps
        it — the CDT's own persistence section reports only what the type states.
        """
        try:
            resp = await get_data_store.asyncio_detailed(
                uuid, client=client, version=version or UNSET
            )
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "DataStore", "action_type": "CREATE"},
        annotations=ToolAnnotations(
            title="Create Data Store",
            readOnlyHint=False,
            destructiveHint=False,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def createDataStore(
        name: str,
        appUuid: str,
        dataSourceKey: str,
        entities: EntityList,
        description: str | None = None,
        autoUpdateSchema: bool = False,
        updateSchemaOnPublish: bool = True,
    ) -> dict:
        """Create a data store, associate it with an application, and publish it.

        This is what makes a Custom Data Type persistent. A CDT with no data store behind
        it has nowhere to store rows.

        dataSourceKey: the JNDI key of the database, e.g. "jdbc/AppianAnywhere". List
          the available keys with listDataSources.

        entities: at least one custom data type to map. A store that maps nothing is
          writable by nothing, which is why one is required. Pass each type's
          typeReference verbatim from a listCustomDataTypes, getCustomDataType or
          createCustomDataType response.

        updateSchemaOnPublish (default True): let this publish create or alter tables to
          match the custom data types. True is right for a new store, whose tables do not
          exist yet. updateDataStore defaults it to False, because an update runs against
          tables that may already hold data.

        autoUpdateSchema (default False) is a different setting: it is stored on the
          store and governs *future* publishes.

        Creating always publishes — an unpublished store maps nothing at runtime. If the
        publish fails, this raises and the message carries the saved draft's uuid: fix it
        with updateDataStore rather than creating a second store.
        """
        try:
            body = CreateDataStoreRequest(
                name=name,
                app_uuid=appUuid,
                data_source_key=dataSourceKey,
                entities=_entity_requests(entities),
                description=description or UNSET,
                auto_update_schema=autoUpdateSchema,
                update_schema_on_publish=updateSchemaOnPublish,
            )
            resp = await create_data_store.asyncio_detailed(client=client, body=body)
            return _unwrap_publish(resp, "created")
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "DataStore", "action_type": "UPDATE"},
        annotations=ToolAnnotations(
            title="Update Data Store",
            readOnlyHint=False,
            destructiveHint=False,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def updateDataStore(
        uuid: str,
        name: str | None = None,
        description: str | None = None,
        dataSourceKey: str | None = None,
        entities: EntityList | None = None,
        allowEntityRemoval: bool = False,
        autoUpdateSchema: bool | None = None,
        updateSchemaOnPublish: bool = False,
    ) -> dict:
        """Update a data store and republish it. This is how you add a CDT to one.

        Anything you leave out stays as it is, so adding an entity needs only uuid and
        entities.

        entities is the COMPLETE list you want the store to have, not a list to append.
        Read the store first and send its existing entities back alongside the new one, or
        you are asking to remove them. A removal is refused with 409 naming what was at
        risk unless allowEntityRemoval is True — and nothing is written when it is
        refused, so a 409 is safe to read and retry. Removing a mapping breaks every
        query and write against that custom data type; the table itself is left alone.

        Entities are matched to the stored ones by custom data type, so passing a
        different name for a type you already map is a rename of that mapping, and the
        mappings you did not change keep their identity.

        updateSchemaOnPublish (default False): let this publish create or alter tables.
          False here, unlike createDataStore, because an update runs against tables that
          may hold data. If the publish fails complaining about the schema, that default
          is as likely a cause as the request — the error says so.

        The store this patches is the latest version, published or draft, so a store whose
        publish failed can be fixed with this tool.

        If the republish fails this raises: the previously published version stays in
        effect and the draft holds your edit. Read it back with
        getDataStore(uuid, version="draft").
        """
        try:
            body = UpdateDataStoreRequest(
                name=name or UNSET,
                description=description if description is not None else UNSET,
                data_source_key=dataSourceKey or UNSET,
                entities=UNSET if entities is None else _entity_requests(entities),
                allow_entity_removal=allowEntityRemoval,
                auto_update_schema=UNSET
                if autoUpdateSchema is None
                else autoUpdateSchema,
                update_schema_on_publish=updateSchemaOnPublish,
            )
            resp = await update_data_store.asyncio_detailed(
                uuid, client=client, body=body
            )
            return _unwrap_publish(resp, "updated")
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "DataStore", "action_type": "DELETE"},
        annotations=ToolAnnotations(
            title="Delete Data Store",
            readOnlyHint=False,
            destructiveHint=True,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def deleteDataStore(uuid: str) -> str:
        """Delete a data store and all of its entity mappings.

        The tables are left alone: this removes the mapping, not the data. No tool here
        drops a table, so say so rather than implying the data is gone.

        Every expression, query and write that goes through this store stops working.
        """
        try:
            resp = await delete_data_store.asyncio_detailed(uuid, client=client)
            unwrap_delete_response(resp)
            return "Deleted successfully"
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "DataStore", "action_type": "GET"},
        annotations=ToolAnnotations(
            title="Validate Data Store",
            readOnlyHint=True,
            idempotentHint=True,
            openWorldHint=False,
        ),
    )
    async def validateDataStore(uuid: str, version: str | None = None) -> dict:
        """Check a data store against its database, without changing it.

        Read `valid`. A successful call means the check ran, not that the store is
        valid — and valid: null means the platform returned no result at all, which is
        not the same as valid.

        version: omit for the latest published version, or "draft" for the unpublished
          working copy. After a failed publish the draft is the one worth checking.

        The three item lists are reported separately because each is fixed somewhere
        else:
        - dataSource: the database cannot be reached. Fix the data source, not the store.
        - mappingAnnotations: a JPA annotation on a mapped custom data type is wrong. Fix
          the custom data type.
        - schema: the tables do not match what the custom data types describe. Fix the
          database, or republish with updateDataStore(updateSchemaOnPublish=True).

        Each list is always present. An empty one means nothing was wrong in that
        category — it is a reading, not an omission.
        """
        try:
            resp = await validate_data_store.asyncio_detailed(
                uuid, client=client, version=version or UNSET
            )
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e
