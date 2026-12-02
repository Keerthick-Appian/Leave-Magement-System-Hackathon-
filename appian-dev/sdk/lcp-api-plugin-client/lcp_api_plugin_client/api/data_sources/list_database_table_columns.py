from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.database_table_column_list import DatabaseTableColumnList
from ...models.error import Error
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    data_source_name: str,
    table_name: str,
    schema: str | Unset = UNSET,
    x_appian_api_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_appian_api_version, Unset):
        headers["X-Appian-Api-Version"] = x_appian_api_version

    params: dict[str, Any] = {}

    params["dataSourceName"] = data_source_name

    params["tableName"] = table_name

    params["schema"] = schema

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/data-sources/tables/columns",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> DatabaseTableColumnList | Error | None:
    if response.status_code == 200:
        response_200 = DatabaseTableColumnList.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())

        return response_404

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
) -> Response[DatabaseTableColumnList | Error]:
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
    table_name: str,
    schema: str | Unset = UNSET,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[DatabaseTableColumnList | Error]:
    """Describe a table's columns, and whether it can back a record type

     Describes one table's or view's columns: the SQL type, the primary key and uniqueness flags, the
    Appian field type Appian recommends, and the other types the column can be read as.

    `suggestedFieldName` and `suggestedDisplayName` are exactly what record-type creation would derive
    from each column name, so a caller can see the default mapping before deciding to override any of it
    with `fieldMappings` — a record field name never has to equal its column name.

    `eligibility` is the same verdict the write paths reach, so it can be checked before writing. A
    composite primary key cannot back a record type at all. No primary key is workable, but only if the
    caller names a `recordIdColumn`.

    **Implementation**: Backed by DataSourceHandler.listTableColumns(). Metadata only: no rows are read
    and no SQL is accepted.

    Args:
        data_source_name (str):
        table_name (str):
        schema (str | Unset):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DatabaseTableColumnList | Error]
    """

    kwargs = _get_kwargs(
        data_source_name=data_source_name,
        table_name=table_name,
        schema=schema,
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
    table_name: str,
    schema: str | Unset = UNSET,
    x_appian_api_version: str | Unset = UNSET,
) -> DatabaseTableColumnList | Error | None:
    """Describe a table's columns, and whether it can back a record type

     Describes one table's or view's columns: the SQL type, the primary key and uniqueness flags, the
    Appian field type Appian recommends, and the other types the column can be read as.

    `suggestedFieldName` and `suggestedDisplayName` are exactly what record-type creation would derive
    from each column name, so a caller can see the default mapping before deciding to override any of it
    with `fieldMappings` — a record field name never has to equal its column name.

    `eligibility` is the same verdict the write paths reach, so it can be checked before writing. A
    composite primary key cannot back a record type at all. No primary key is workable, but only if the
    caller names a `recordIdColumn`.

    **Implementation**: Backed by DataSourceHandler.listTableColumns(). Metadata only: no rows are read
    and no SQL is accepted.

    Args:
        data_source_name (str):
        table_name (str):
        schema (str | Unset):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DatabaseTableColumnList | Error
    """

    return sync_detailed(
        client=client,
        data_source_name=data_source_name,
        table_name=table_name,
        schema=schema,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    data_source_name: str,
    table_name: str,
    schema: str | Unset = UNSET,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[DatabaseTableColumnList | Error]:
    """Describe a table's columns, and whether it can back a record type

     Describes one table's or view's columns: the SQL type, the primary key and uniqueness flags, the
    Appian field type Appian recommends, and the other types the column can be read as.

    `suggestedFieldName` and `suggestedDisplayName` are exactly what record-type creation would derive
    from each column name, so a caller can see the default mapping before deciding to override any of it
    with `fieldMappings` — a record field name never has to equal its column name.

    `eligibility` is the same verdict the write paths reach, so it can be checked before writing. A
    composite primary key cannot back a record type at all. No primary key is workable, but only if the
    caller names a `recordIdColumn`.

    **Implementation**: Backed by DataSourceHandler.listTableColumns(). Metadata only: no rows are read
    and no SQL is accepted.

    Args:
        data_source_name (str):
        table_name (str):
        schema (str | Unset):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DatabaseTableColumnList | Error]
    """

    kwargs = _get_kwargs(
        data_source_name=data_source_name,
        table_name=table_name,
        schema=schema,
        x_appian_api_version=x_appian_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    data_source_name: str,
    table_name: str,
    schema: str | Unset = UNSET,
    x_appian_api_version: str | Unset = UNSET,
) -> DatabaseTableColumnList | Error | None:
    """Describe a table's columns, and whether it can back a record type

     Describes one table's or view's columns: the SQL type, the primary key and uniqueness flags, the
    Appian field type Appian recommends, and the other types the column can be read as.

    `suggestedFieldName` and `suggestedDisplayName` are exactly what record-type creation would derive
    from each column name, so a caller can see the default mapping before deciding to override any of it
    with `fieldMappings` — a record field name never has to equal its column name.

    `eligibility` is the same verdict the write paths reach, so it can be checked before writing. A
    composite primary key cannot back a record type at all. No primary key is workable, but only if the
    caller names a `recordIdColumn`.

    **Implementation**: Backed by DataSourceHandler.listTableColumns(). Metadata only: no rows are read
    and no SQL is accepted.

    Args:
        data_source_name (str):
        table_name (str):
        schema (str | Unset):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DatabaseTableColumnList | Error
    """

    return (
        await asyncio_detailed(
            client=client,
            data_source_name=data_source_name,
            table_name=table_name,
            schema=schema,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
