from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.create_record_type_request import CreateRecordTypeRequest
from ...models.error import Error
from ...models.record_type import RecordType
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: CreateRecordTypeRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_appian_api_version, Unset):
        headers["X-Appian-Api-Version"] = x_appian_api_version

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/record-types",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | RecordType | None:
    if response.status_code == 201:
        response_201 = RecordType.from_dict(response.json())

        return response_201

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | RecordType]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CreateRecordTypeRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | RecordType]:
    """Create a new record type

     Creates a new Appian record type with its fields and source configuration.
    Accepts a JSON configuration object and returns the created record type with
    generated UUIDs and metadata.

    Relationships are not part of this request: create the record type first, then add
    each relationship with POST /record-types/{uuid}/relationships, which needs the
    field UUIDs this response assigns.

    **Field Types**: TEXT, NUMBER, INTEGER, DECIMAL, DATE, DATETIME, BOOLEAN, USER, GROUP, DOCUMENT,
    FOLDER, EXTRA_LONG_TEXT

    **Source Types**: DATABASE, WEB_SERVICE, PROCESS, SALESFORCE, SNOWFLAKE

    **Existing tables**: with `createTable: false` the record type is built on a table that
    already exists. Pass `tableName` and `fieldMappings`, which is required here and names the
    columns to map as fields — one entry per column you want, since a record type's fields are
    rarely one per column of its table. The record id column is mapped whether or not you name
    it. `fields` is not accepted: no table is being created.

    The discovery endpoints are how the table and its columns are found rather than guessed:
    `GET /data-sources` lists every value `dataSourceName` accepts,
    `GET /data-sources/tables` the tables and views in one of them, and
    `GET /data-sources/tables/columns` the columns, the field name and type each one would map
    to, and whether the table can back a record type at all.

    Args:
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (CreateRecordTypeRequest): Request body for creating a new record type with flattened
            source configuration.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RecordType]
    """

    kwargs = _get_kwargs(
        body=body,
        x_appian_api_version=x_appian_api_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: CreateRecordTypeRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | RecordType | None:
    """Create a new record type

     Creates a new Appian record type with its fields and source configuration.
    Accepts a JSON configuration object and returns the created record type with
    generated UUIDs and metadata.

    Relationships are not part of this request: create the record type first, then add
    each relationship with POST /record-types/{uuid}/relationships, which needs the
    field UUIDs this response assigns.

    **Field Types**: TEXT, NUMBER, INTEGER, DECIMAL, DATE, DATETIME, BOOLEAN, USER, GROUP, DOCUMENT,
    FOLDER, EXTRA_LONG_TEXT

    **Source Types**: DATABASE, WEB_SERVICE, PROCESS, SALESFORCE, SNOWFLAKE

    **Existing tables**: with `createTable: false` the record type is built on a table that
    already exists. Pass `tableName` and `fieldMappings`, which is required here and names the
    columns to map as fields — one entry per column you want, since a record type's fields are
    rarely one per column of its table. The record id column is mapped whether or not you name
    it. `fields` is not accepted: no table is being created.

    The discovery endpoints are how the table and its columns are found rather than guessed:
    `GET /data-sources` lists every value `dataSourceName` accepts,
    `GET /data-sources/tables` the tables and views in one of them, and
    `GET /data-sources/tables/columns` the columns, the field name and type each one would map
    to, and whether the table can back a record type at all.

    Args:
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (CreateRecordTypeRequest): Request body for creating a new record type with flattened
            source configuration.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RecordType
    """

    return sync_detailed(
        client=client,
        body=body,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CreateRecordTypeRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | RecordType]:
    """Create a new record type

     Creates a new Appian record type with its fields and source configuration.
    Accepts a JSON configuration object and returns the created record type with
    generated UUIDs and metadata.

    Relationships are not part of this request: create the record type first, then add
    each relationship with POST /record-types/{uuid}/relationships, which needs the
    field UUIDs this response assigns.

    **Field Types**: TEXT, NUMBER, INTEGER, DECIMAL, DATE, DATETIME, BOOLEAN, USER, GROUP, DOCUMENT,
    FOLDER, EXTRA_LONG_TEXT

    **Source Types**: DATABASE, WEB_SERVICE, PROCESS, SALESFORCE, SNOWFLAKE

    **Existing tables**: with `createTable: false` the record type is built on a table that
    already exists. Pass `tableName` and `fieldMappings`, which is required here and names the
    columns to map as fields — one entry per column you want, since a record type's fields are
    rarely one per column of its table. The record id column is mapped whether or not you name
    it. `fields` is not accepted: no table is being created.

    The discovery endpoints are how the table and its columns are found rather than guessed:
    `GET /data-sources` lists every value `dataSourceName` accepts,
    `GET /data-sources/tables` the tables and views in one of them, and
    `GET /data-sources/tables/columns` the columns, the field name and type each one would map
    to, and whether the table can back a record type at all.

    Args:
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (CreateRecordTypeRequest): Request body for creating a new record type with flattened
            source configuration.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RecordType]
    """

    kwargs = _get_kwargs(
        body=body,
        x_appian_api_version=x_appian_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: CreateRecordTypeRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | RecordType | None:
    """Create a new record type

     Creates a new Appian record type with its fields and source configuration.
    Accepts a JSON configuration object and returns the created record type with
    generated UUIDs and metadata.

    Relationships are not part of this request: create the record type first, then add
    each relationship with POST /record-types/{uuid}/relationships, which needs the
    field UUIDs this response assigns.

    **Field Types**: TEXT, NUMBER, INTEGER, DECIMAL, DATE, DATETIME, BOOLEAN, USER, GROUP, DOCUMENT,
    FOLDER, EXTRA_LONG_TEXT

    **Source Types**: DATABASE, WEB_SERVICE, PROCESS, SALESFORCE, SNOWFLAKE

    **Existing tables**: with `createTable: false` the record type is built on a table that
    already exists. Pass `tableName` and `fieldMappings`, which is required here and names the
    columns to map as fields — one entry per column you want, since a record type's fields are
    rarely one per column of its table. The record id column is mapped whether or not you name
    it. `fields` is not accepted: no table is being created.

    The discovery endpoints are how the table and its columns are found rather than guessed:
    `GET /data-sources` lists every value `dataSourceName` accepts,
    `GET /data-sources/tables` the tables and views in one of them, and
    `GET /data-sources/tables/columns` the columns, the field name and type each one would map
    to, and whether the table can back a record type at all.

    Args:
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (CreateRecordTypeRequest): Request body for creating a new record type with flattened
            source configuration.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RecordType
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
