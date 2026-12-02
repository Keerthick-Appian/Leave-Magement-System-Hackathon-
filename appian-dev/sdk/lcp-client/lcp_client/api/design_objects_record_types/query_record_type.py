from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.query_record_type_request import QueryRecordTypeRequest
from ...models.query_record_type_response import QueryRecordTypeResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    appian_id: str,
    *,
    body: QueryRecordTypeRequest,
    limit: int | Unset = 50,
    offset: int | None | Unset = 0,
    x_appian_api_version: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["X-Appian-Api-Version"] = x_appian_api_version

    params: dict[str, Any] = {}

    params["limit"] = limit

    json_offset: int | None | Unset
    if isinstance(offset, Unset):
        json_offset = UNSET
    else:
        json_offset = offset
    params["offset"] = json_offset

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/design-objects/record-types/{appian_id}/data".format(
            appian_id=quote(str(appian_id), safe=""),
        ),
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

    if response.status_code == 403:
        response_403 = ErrorResponse.from_dict(response.json())

        return response_403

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
    appian_id: str,
    *,
    client: AuthenticatedClient,
    body: QueryRecordTypeRequest,
    limit: int | Unset = 50,
    offset: int | None | Unset = 0,
    x_appian_api_version: str,
) -> Response[ErrorResponse | QueryRecordTypeResponse]:
    """Query record type data

     Query record type data with filters, sorting, and pagination. Retrieving
    related record fields or filtering/sorting by related record fields is
    currently unsupported.

    Args:
        appian_id (str):
        limit (int | Unset):  Default: 50.
        offset (int | None | Unset):  Default: 0.
        x_appian_api_version (str):  Example: 2026-01-08.
        body (QueryRecordTypeRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | QueryRecordTypeResponse]
    """

    kwargs = _get_kwargs(
        appian_id=appian_id,
        body=body,
        limit=limit,
        offset=offset,
        x_appian_api_version=x_appian_api_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    appian_id: str,
    *,
    client: AuthenticatedClient,
    body: QueryRecordTypeRequest,
    limit: int | Unset = 50,
    offset: int | None | Unset = 0,
    x_appian_api_version: str,
) -> ErrorResponse | QueryRecordTypeResponse | None:
    """Query record type data

     Query record type data with filters, sorting, and pagination. Retrieving
    related record fields or filtering/sorting by related record fields is
    currently unsupported.

    Args:
        appian_id (str):
        limit (int | Unset):  Default: 50.
        offset (int | None | Unset):  Default: 0.
        x_appian_api_version (str):  Example: 2026-01-08.
        body (QueryRecordTypeRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | QueryRecordTypeResponse
    """

    return sync_detailed(
        appian_id=appian_id,
        client=client,
        body=body,
        limit=limit,
        offset=offset,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    appian_id: str,
    *,
    client: AuthenticatedClient,
    body: QueryRecordTypeRequest,
    limit: int | Unset = 50,
    offset: int | None | Unset = 0,
    x_appian_api_version: str,
) -> Response[ErrorResponse | QueryRecordTypeResponse]:
    """Query record type data

     Query record type data with filters, sorting, and pagination. Retrieving
    related record fields or filtering/sorting by related record fields is
    currently unsupported.

    Args:
        appian_id (str):
        limit (int | Unset):  Default: 50.
        offset (int | None | Unset):  Default: 0.
        x_appian_api_version (str):  Example: 2026-01-08.
        body (QueryRecordTypeRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | QueryRecordTypeResponse]
    """

    kwargs = _get_kwargs(
        appian_id=appian_id,
        body=body,
        limit=limit,
        offset=offset,
        x_appian_api_version=x_appian_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    appian_id: str,
    *,
    client: AuthenticatedClient,
    body: QueryRecordTypeRequest,
    limit: int | Unset = 50,
    offset: int | None | Unset = 0,
    x_appian_api_version: str,
) -> ErrorResponse | QueryRecordTypeResponse | None:
    """Query record type data

     Query record type data with filters, sorting, and pagination. Retrieving
    related record fields or filtering/sorting by related record fields is
    currently unsupported.

    Args:
        appian_id (str):
        limit (int | Unset):  Default: 50.
        offset (int | None | Unset):  Default: 0.
        x_appian_api_version (str):  Example: 2026-01-08.
        body (QueryRecordTypeRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | QueryRecordTypeResponse
    """

    return (
        await asyncio_detailed(
            appian_id=appian_id,
            client=client,
            body=body,
            limit=limit,
            offset=offset,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
