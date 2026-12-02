from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.query_record_type_response import QueryRecordTypeResponse
from ...models.sql_query_record_type_request import SQLQueryRecordTypeRequest
from ...types import Response


def _get_kwargs(
    *,
    body: SQLQueryRecordTypeRequest,
    x_appian_api_version: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["X-Appian-Api-Version"] = x_appian_api_version

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/design-objects/record-types/query/sql",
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
    x_appian_api_version: str,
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
    - Qualification: All column references must be fully qualified with the
      table name or alias (e.g., `SELECT t.field_name` instead of
      `SELECT field_name`).
    - Alias: An alias may not start with the `_` character. Aliases are
      recommended for any non-column projections (e.g.
      `SELECT SUM(orders.total) AS max_order_amount`).

    Args:
        x_appian_api_version (str):  Example: 2026-01-08.
        body (SQLQueryRecordTypeRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | QueryRecordTypeResponse]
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
    client: AuthenticatedClient,
    body: SQLQueryRecordTypeRequest,
    x_appian_api_version: str,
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
    - Qualification: All column references must be fully qualified with the
      table name or alias (e.g., `SELECT t.field_name` instead of
      `SELECT field_name`).
    - Alias: An alias may not start with the `_` character. Aliases are
      recommended for any non-column projections (e.g.
      `SELECT SUM(orders.total) AS max_order_amount`).

    Args:
        x_appian_api_version (str):  Example: 2026-01-08.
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
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: SQLQueryRecordTypeRequest,
    x_appian_api_version: str,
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
    - Qualification: All column references must be fully qualified with the
      table name or alias (e.g., `SELECT t.field_name` instead of
      `SELECT field_name`).
    - Alias: An alias may not start with the `_` character. Aliases are
      recommended for any non-column projections (e.g.
      `SELECT SUM(orders.total) AS max_order_amount`).

    Args:
        x_appian_api_version (str):  Example: 2026-01-08.
        body (SQLQueryRecordTypeRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | QueryRecordTypeResponse]
    """

    kwargs = _get_kwargs(
        body=body,
        x_appian_api_version=x_appian_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: SQLQueryRecordTypeRequest,
    x_appian_api_version: str,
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
    - Qualification: All column references must be fully qualified with the
      table name or alias (e.g., `SELECT t.field_name` instead of
      `SELECT field_name`).
    - Alias: An alias may not start with the `_` character. Aliases are
      recommended for any non-column projections (e.g.
      `SELECT SUM(orders.total) AS max_order_amount`).

    Args:
        x_appian_api_version (str):  Example: 2026-01-08.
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
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
