"""Data Sources domain MCP tools — read-only database discovery.

Metadata only: these tools report databases, tables and columns so a record type can
be built on a table that already exists, or moved onto another one. No rows are read
and no SQL is accepted. To read or write rows, use the record data tools, which go
through the record type rather than the table.
"""

from typing import Annotated

from lcp_api_plugin_client.api.data_sources import (
    list_data_sources,
    list_database_table_columns,
    list_database_tables,
)
from lcp_api_plugin_client.types import UNSET
from pydantic import Field

from . import _safe_to_dict, tool_error, unwrap_response
from mcp.types import ToolAnnotations


def register_tools(mcp, client):

    @mcp.tool(
        meta={"object_type": "Data Source", "action_type": "GET"},
        annotations=ToolAnnotations(
            title="List Data Sources",
            readOnlyHint=True,
            destructiveHint=False,
            idempotentHint=True,
            openWorldHint=False,
        ),
    )
    async def listDataSources() -> dict:
        """List the data sources a record type can be built on.

        Per data source: dataSourceName, displayName, database type and default schema.
        dataSourceName is a JNDI-style key such as 'jdbc/Appian' — it is what
        createRecordType and changeRecordTypeSource take under the same name.

        Most environments have exactly one, in which case dataSourceName can be omitted
        when creating a record type.
        """
        try:
            resp = await list_data_sources.asyncio_detailed(client=client)
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Data Source", "action_type": "GET"},
        annotations=ToolAnnotations(
            title="List Database Tables",
            readOnlyHint=True,
            destructiveHint=False,
            idempotentHint=True,
            openWorldHint=False,
        ),
    )
    async def listDatabaseTables(
        dataSourceName: Annotated[
            str,
            Field(description="Data source identifier from listDataSources, e.g. 'jdbc/Appian'."),
        ],
        schema: Annotated[
            str,
            Field(
                description=(
                    "Schema to list. Defaults to the data source's default schema. The response "
                    "reports every schema the data source has, so a wrong guess is one call from "
                    "being corrected."
                )
            ),
        ] = None,
        includeViews: Annotated[
            bool,
            Field(description="Include views as well as tables. A view can back a record type."),
        ] = True,
        query: Annotated[
            str,
            Field(
                description=("Case-insensitive substring of the table name. Omit to list every table in the schema.")
            ),
        ] = None,
        limit: Annotated[
            int,
            Field(description="Page size. Defaults to 50, capped at 1000."),
        ] = None,
        offset: Annotated[
            int,
            Field(description="Matching tables to skip. Defaults to 0."),
        ] = None,
    ) -> dict:
        """List one page of the tables and views in a schema of a data source.

        Use this to find the table to pass as tableName to createRecordType with
        createTable=False, or to changeRecordTypeSource. A view is a legitimate record
        source but reports no primary key, so it needs an explicit recordIdColumn.

        A production schema can hold thousands of tables, so this pages: total counts the
        tables matching query, not the ones returned. Filter with query rather than walking
        pages when you know part of the name.
        """
        try:
            resp = await list_database_tables.asyncio_detailed(
                client=client,
                data_source_name=dataSourceName,
                schema=schema or UNSET,
                include_views=includeViews,
                query=query or UNSET,
                limit=limit if limit is not None else UNSET,
                offset=offset if offset is not None else UNSET,
            )
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Data Source", "action_type": "GET"},
        annotations=ToolAnnotations(
            title="List Database Table Columns",
            readOnlyHint=True,
            destructiveHint=False,
            idempotentHint=True,
            openWorldHint=False,
        ),
    )
    async def listDatabaseTableColumns(
        dataSourceName: Annotated[
            str,
            Field(description="Data source identifier from listDataSources, e.g. 'jdbc/Appian'."),
        ],
        tableName: Annotated[
            str,
            Field(description="Table or view name, from listDatabaseTables."),
        ],
        schema: Annotated[
            str,
            Field(description="Schema the table is in. Defaults to the data source's default schema."),
        ] = None,
    ) -> dict:
        """Describe a table's columns, and whether it can back a record type.

        Every column, not a page of them: choosing which ones to map needs the whole set.

        Per column: the SQL type, the primary key and uniqueness flags, the Appian field
        type Appian recommends (recommendedType), the other types the column can be read
        as (interchangeableTypes — the only values a fieldMappings type is accepted from),
        and suggestedFieldName/suggestedDisplayName: what a fieldMappings entry naming this
        column would default to. Read those before overriding anything — a record field
        name never has to equal its column name, but it does not have to differ either.

        This is the call to make before createRecordType with createTable=False, which
        requires a fieldMappings entry per column you want as a field.

        eligibility is the same verdict the write paths reach, so check it before writing.
        A composite primary key cannot back a record type at all. No primary key is
        workable, but only with an explicit recordIdColumn.
        """
        try:
            resp = await list_database_table_columns.asyncio_detailed(
                client=client,
                data_source_name=dataSourceName,
                table_name=tableName,
                schema=schema or UNSET,
            )
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e
