from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.database_table_list import DatabaseTableList
from ...models.error import Error
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    data_source_name: str,
    schema: str | Unset = UNSET,
    include_views: bool | Unset = True,
    query: str | Unset = UNSET,
    limit: int | Unset = 50,
    offset: int | Unset = 0,
    x_appian_api_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_appian_api_version, Unset):
        headers["X-Appian-Api-Version"] = x_appian_api_version

    params: dict[str, Any] = {}

    params["dataSourceName"] = data_source_name

    params["schema"] = schema

    params["includeViews"] = include_views

    params["query"] = query

    params["limit"] = limit

    params["offset"] = offset

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/data-sources/tables",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> DatabaseTableList | Error | None:
    if response.status_code == 200:
        response_200 = DatabaseTableList.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())

        return response_500

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[DatabaseTableList | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    data_source_name: str,
    schema: str | Unset = UNSET,
    include_views: bool | Unset = True,
    query: str | Unset = UNSET,
    limit: int | Unset = 50,
    offset: int | Unset = 0,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[DatabaseTableList | Error]:
    """List the tables and views in a data source

     Lists the tables in one schema of a data source, and — unless `includeViews=false` — its views,
    which are legitimate record sources too.

    The data source is a query parameter rather than a path parameter because its identifier is a JNDI-
    style key such as `jdbc/Appian`, and a slash cannot survive a path segment.

    The response also reports the schema searched, the data source's default schema, and every schema it
    has, so a caller that guessed the wrong schema can correct itself in one more call.

    A schema can hold thousands of tables, so this endpoint filters and pages like every other listing:
    `query` matches the table name case-insensitively as a substring, `limit` defaults to 50 (capped at
    1000) and `offset` walks the pages. `total` counts the tables matching `query`, not the ones
    returned, so a caller can see how much it has not been shown.

    **Implementation**: Backed by DataSourceHandler.listTables(). Filtering happens before paging, so
    `total` does not change as `offset` moves.

    Args:
        data_source_name (str):
        schema (str | Unset):
        include_views (bool | Unset):  Default: True.
        query (str | Unset):
        limit (int | Unset):  Default: 50.
        offset (int | Unset):  Default: 0.
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DatabaseTableList | Error]
    """

    kwargs = _get_kwargs(
        data_source_name=data_source_name,
        schema=schema,
        include_views=include_views,
        query=query,
        limit=limit,
        offset=offset,
        x_appian_api_version=x_appian_api_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    data_source_name: str,
    schema: str | Unset = UNSET,
    include_views: bool | Unset = True,
    query: str | Unset = UNSET,
    limit: int | Unset = 50,
    offset: int | Unset = 0,
    x_appian_api_version: str | Unset = UNSET,
) -> DatabaseTableList | Error | None:
    """List the tables and views in a data source

     Lists the tables in one schema of a data source, and — unless `includeViews=false` — its views,
    which are legitimate record sources too.

    The data source is a query parameter rather than a path parameter because its identifier is a JNDI-
    style key such as `jdbc/Appian`, and a slash cannot survive a path segment.

    The response also reports the schema searched, the data source's default schema, and every schema it
    has, so a caller that guessed the wrong schema can correct itself in one more call.

    A schema can hold thousands of tables, so this endpoint filters and pages like every other listing:
    `query` matches the table name case-insensitively as a substring, `limit` defaults to 50 (capped at
    1000) and `offset` walks the pages. `total` counts the tables matching `query`, not the ones
    returned, so a caller can see how much it has not been shown.

    **Implementation**: Backed by DataSourceHandler.listTables(). Filtering happens before paging, so
    `total` does not change as `offset` moves.

    Args:
        data_source_name (str):
        schema (str | Unset):
        include_views (bool | Unset):  Default: True.
        query (str | Unset):
        limit (int | Unset):  Default: 50.
        offset (int | Unset):  Default: 0.
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DatabaseTableList | Error
    """

    return sync_detailed(
        client=client,
        data_source_name=data_source_name,
        schema=schema,
        include_views=include_views,
        query=query,
        limit=limit,
        offset=offset,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    data_source_name: str,
    schema: str | Unset = UNSET,
    include_views: bool | Unset = True,
    query: str | Unset = UNSET,
    limit: int | Unset = 50,
    offset: int | Unset = 0,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[DatabaseTableList | Error]:
    """List the tables and views in a data source

     Lists the tables in one schema of a data source, and — unless `includeViews=false` — its views,
    which are legitimate record sources too.

    The data source is a query parameter rather than a path parameter because its identifier is a JNDI-
    style key such as `jdbc/Appian`, and a slash cannot survive a path segment.

    The response also reports the schema searched, the data source's default schema, and every schema it
    has, so a caller that guessed the wrong schema can correct itself in one more call.

    A schema can hold thousands of tables, so this endpoint filters and pages like every other listing:
    `query` matches the table name case-insensitively as a substring, `limit` defaults to 50 (capped at
    1000) and `offset` walks the pages. `total` counts the tables matching `query`, not the ones
    returned, so a caller can see how much it has not been shown.

    **Implementation**: Backed by DataSourceHandler.listTables(). Filtering happens before paging, so
    `total` does not change as `offset` moves.

    Args:
        data_source_name (str):
        schema (str | Unset):
        include_views (bool | Unset):  Default: True.
        query (str | Unset):
        limit (int | Unset):  Default: 50.
        offset (int | Unset):  Default: 0.
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DatabaseTableList | Error]
    """

    kwargs = _get_kwargs(
        data_source_name=data_source_name,
        schema=schema,
        include_views=include_views,
        query=query,
        limit=limit,
        offset=offset,
        x_appian_api_version=x_appian_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    data_source_name: str,
    schema: str | Unset = UNSET,
    include_views: bool | Unset = True,
    query: str | Unset = UNSET,
    limit: int | Unset = 50,
    offset: int | Unset = 0,
    x_appian_api_version: str | Unset = UNSET,
) -> DatabaseTableList | Error | None:
    """List the tables and views in a data source

     Lists the tables in one schema of a data source, and — unless `includeViews=false` — its views,
    which are legitimate record sources too.

    The data source is a query parameter rather than a path parameter because its identifier is a JNDI-
    style key such as `jdbc/Appian`, and a slash cannot survive a path segment.

    The response also reports the schema searched, the data source's default schema, and every schema it
    has, so a caller that guessed the wrong schema can correct itself in one more call.

    A schema can hold thousands of tables, so this endpoint filters and pages like every other listing:
    `query` matches the table name case-insensitively as a substring, `limit` defaults to 50 (capped at
    1000) and `offset` walks the pages. `total` counts the tables matching `query`, not the ones
    returned, so a caller can see how much it has not been shown.

    **Implementation**: Backed by DataSourceHandler.listTables(). Filtering happens before paging, so
    `total` does not change as `offset` moves.

    Args:
        data_source_name (str):
        schema (str | Unset):
        include_views (bool | Unset):  Default: True.
        query (str | Unset):
        limit (int | Unset):  Default: 50.
        offset (int | Unset):  Default: 0.
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DatabaseTableList | Error
    """

    return (
        await asyncio_detailed(
            client=client,
            data_source_name=data_source_name,
            schema=schema,
            include_views=include_views,
            query=query,
            limit=limit,
            offset=offset,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
