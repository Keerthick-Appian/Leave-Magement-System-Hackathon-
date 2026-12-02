from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.query_record_type_response import QueryRecordTypeResponse
from ...models.sql_query_record_type_request import SQLQueryRecordTypeRequest
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: SQLQueryRecordTypeRequest,
    uuids: str | Unset = UNSET,
    x_appian_api_version: str,
    x_appian_query_source: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["X-Appian-Api-Version"] = x_appian_api_version

    if not isinstance(x_appian_query_source, Unset):
        headers["X-Appian-Query-Source"] = x_appian_query_source

    params: dict[str, Any] = {}

    params["uuids"] = uuids

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/design-objects/record-types/query/sql",
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | QueryRecordTypeResponse | None:
    if response.status_code == 200:
        response_200 = QueryRecordTypeResponse.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = ErrorResponse.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = ErrorResponse.from_dict(response.json())

        return response_401

    if response.status_code == 501:
        response_501 = ErrorResponse.from_dict(response.json())

        return response_501

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ErrorResponse | QueryRecordTypeResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: SQLQueryRecordTypeRequest,
    uuids: str | Unset = UNSET,
    x_appian_api_version: str,
    x_appian_query_source: str | Unset = UNSET,
) -> Response[ErrorResponse | QueryRecordTypeResponse]:
    """Query record type data using SQL

     Execute a read-only SQL query against record type data.

    This endpoint supports the full PostgreSQL dialect including joins on
    record relationships. Only `SELECT` statements are allowed; any attempts
    to modify data (e.g., `INSERT`, `UPDATE`, `DELETE`, `DROP`) will result
    in an error.

    Schema & input validations:
    - Tables: Table names correspond to the `sqlName` of SQL-enabled record
      types. (Refer to `GET /design-objects/record-types?capabilities=sql`
      for a list of available record types).
    - Columns: Column names correspond to field names on the record type.
    - Aliases: Aliases are recommended for any non-column projections (e.g.
      `SELECT SUM(orders.total) AS max_order_amount`).

    Args:
        uuids (str | Unset):
        x_appian_api_version (str):  Example: 2026-01-08.
        x_appian_query_source (str | Unset):
        body (SQLQueryRecordTypeRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | QueryRecordTypeResponse]
    """

    kwargs = _get_kwargs(
        body=body,
        uuids=uuids,
        x_appian_api_version=x_appian_api_version,
        x_appian_query_source=x_appian_query_source,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    body: SQLQueryRecordTypeRequest,
    uuids: str | Unset = UNSET,
    x_appian_api_version: str,
    x_appian_query_source: str | Unset = UNSET,
) -> ErrorResponse | QueryRecordTypeResponse | None:
    """Query record type data using SQL

     Execute a read-only SQL query against record type data.

    This endpoint supports the full PostgreSQL dialect including joins on
    record relationships. Only `SELECT` statements are allowed; any attempts
    to modify data (e.g., `INSERT`, `UPDATE`, `DELETE`, `DROP`) will result
    in an error.

    Schema & input validations:
    - Tables: Table names correspond to the `sqlName` of SQL-enabled record
      types. (Refer to `GET /design-objects/record-types?capabilities=sql`
      for a list of available record types).
    - Columns: Column names correspond to field names on the record type.
    - Aliases: Aliases are recommended for any non-column projections (e.g.
      `SELECT SUM(orders.total) AS max_order_amount`).

    Args:
        uuids (str | Unset):
        x_appian_api_version (str):  Example: 2026-01-08.
        x_appian_query_source (str | Unset):
        body (SQLQueryRecordTypeRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | QueryRecordTypeResponse
    """

    return sync_detailed(
        client=client,
        body=body,
        uuids=uuids,
        x_appian_api_version=x_appian_api_version,
        x_appian_query_source=x_appian_query_source,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: SQLQueryRecordTypeRequest,
    uuids: str | Unset = UNSET,
    x_appian_api_version: str,
    x_appian_query_source: str | Unset = UNSET,
) -> Response[ErrorResponse | QueryRecordTypeResponse]:
    """Query record type data using SQL

     Execute a read-only SQL query against record type data.

    This endpoint supports the full PostgreSQL dialect including joins on
    record relationships. Only `SELECT` statements are allowed; any attempts
    to modify data (e.g., `INSERT`, `UPDATE`, `DELETE`, `DROP`) will result
    in an error.

    Schema & input validations:
    - Tables: Table names correspond to the `sqlName` of SQL-enabled record
      types. (Refer to `GET /design-objects/record-types?capabilities=sql`
      for a list of available record types).
    - Columns: Column names correspond to field names on the record type.
    - Aliases: Aliases are recommended for any non-column projections (e.g.
      `SELECT SUM(orders.total) AS max_order_amount`).

    Args:
        uuids (str | Unset):
        x_appian_api_version (str):  Example: 2026-01-08.
        x_appian_query_source (str | Unset):
        body (SQLQueryRecordTypeRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | QueryRecordTypeResponse]
    """

    kwargs = _get_kwargs(
        body=body,
        uuids=uuids,
        x_appian_api_version=x_appian_api_version,
        x_appian_query_source=x_appian_query_source,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: SQLQueryRecordTypeRequest,
    uuids: str | Unset = UNSET,
    x_appian_api_version: str,
    x_appian_query_source: str | Unset = UNSET,
) -> ErrorResponse | QueryRecordTypeResponse | None:
    """Query record type data using SQL

     Execute a read-only SQL query against record type data.

    This endpoint supports the full PostgreSQL dialect including joins on
    record relationships. Only `SELECT` statements are allowed; any attempts
    to modify data (e.g., `INSERT`, `UPDATE`, `DELETE`, `DROP`) will result
    in an error.

    Schema & input validations:
    - Tables: Table names correspond to the `sqlName` of SQL-enabled record
      types. (Refer to `GET /design-objects/record-types?capabilities=sql`
      for a list of available record types).
    - Columns: Column names correspond to field names on the record type.
    - Aliases: Aliases are recommended for any non-column projections (e.g.
      `SELECT SUM(orders.total) AS max_order_amount`).

    Args:
        uuids (str | Unset):
        x_appian_api_version (str):  Example: 2026-01-08.
        x_appian_query_source (str | Unset):
        body (SQLQueryRecordTypeRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | QueryRecordTypeResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            uuids=uuids,
            x_appian_api_version=x_appian_api_version,
            x_appian_query_source=x_appian_query_source,
        )
    ).parsed
