from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.report_list import ReportList
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    name: str | Unset = UNSET,
    record_type_appian_id: str | Unset = UNSET,
    business_process_appian_id: str | Unset = UNSET,
    expand: str | Unset = UNSET,
    limit: int | Unset = 50,
    offset: int | None | Unset = 0,
    x_appian_api_version: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["X-Appian-Api-Version"] = x_appian_api_version

    params: dict[str, Any] = {}

    params["name"] = name

    params["recordTypeAppianId"] = record_type_appian_id

    params["businessProcessAppianId"] = business_process_appian_id

    params["expand"] = expand

    params["limit"] = limit

    json_offset: int | None | Unset
    if isinstance(offset, Unset):
        json_offset = UNSET
    else:
        json_offset = offset
    params["offset"] = json_offset

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/design-objects/reports",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | ReportList | None:
    if response.status_code == 200:
        response_200 = ReportList.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = ErrorResponse.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = ErrorResponse.from_dict(response.json())

        return response_401

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ErrorResponse | ReportList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    name: str | Unset = UNSET,
    record_type_appian_id: str | Unset = UNSET,
    business_process_appian_id: str | Unset = UNSET,
    expand: str | Unset = UNSET,
    limit: int | Unset = 50,
    offset: int | None | Unset = 0,
    x_appian_api_version: str,
) -> Response[ErrorResponse | ReportList]:
    """List all reports

     Returns a paginated list of reports. Use query parameters to filter by name
    or backing record type. Use expand to include sub-resource details.

    Args:
        name (str | Unset):
        record_type_appian_id (str | Unset):
        business_process_appian_id (str | Unset):
        expand (str | Unset):
        limit (int | Unset):  Default: 50.
        offset (int | None | Unset):  Default: 0.
        x_appian_api_version (str):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | ReportList]
    """

    kwargs = _get_kwargs(
        name=name,
        record_type_appian_id=record_type_appian_id,
        business_process_appian_id=business_process_appian_id,
        expand=expand,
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
    client: AuthenticatedClient,
    name: str | Unset = UNSET,
    record_type_appian_id: str | Unset = UNSET,
    business_process_appian_id: str | Unset = UNSET,
    expand: str | Unset = UNSET,
    limit: int | Unset = 50,
    offset: int | None | Unset = 0,
    x_appian_api_version: str,
) -> ErrorResponse | ReportList | None:
    """List all reports

     Returns a paginated list of reports. Use query parameters to filter by name
    or backing record type. Use expand to include sub-resource details.

    Args:
        name (str | Unset):
        record_type_appian_id (str | Unset):
        business_process_appian_id (str | Unset):
        expand (str | Unset):
        limit (int | Unset):  Default: 50.
        offset (int | None | Unset):  Default: 0.
        x_appian_api_version (str):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | ReportList
    """

    return sync_detailed(
        client=client,
        name=name,
        record_type_appian_id=record_type_appian_id,
        business_process_appian_id=business_process_appian_id,
        expand=expand,
        limit=limit,
        offset=offset,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    name: str | Unset = UNSET,
    record_type_appian_id: str | Unset = UNSET,
    business_process_appian_id: str | Unset = UNSET,
    expand: str | Unset = UNSET,
    limit: int | Unset = 50,
    offset: int | None | Unset = 0,
    x_appian_api_version: str,
) -> Response[ErrorResponse | ReportList]:
    """List all reports

     Returns a paginated list of reports. Use query parameters to filter by name
    or backing record type. Use expand to include sub-resource details.

    Args:
        name (str | Unset):
        record_type_appian_id (str | Unset):
        business_process_appian_id (str | Unset):
        expand (str | Unset):
        limit (int | Unset):  Default: 50.
        offset (int | None | Unset):  Default: 0.
        x_appian_api_version (str):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | ReportList]
    """

    kwargs = _get_kwargs(
        name=name,
        record_type_appian_id=record_type_appian_id,
        business_process_appian_id=business_process_appian_id,
        expand=expand,
        limit=limit,
        offset=offset,
        x_appian_api_version=x_appian_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    name: str | Unset = UNSET,
    record_type_appian_id: str | Unset = UNSET,
    business_process_appian_id: str | Unset = UNSET,
    expand: str | Unset = UNSET,
    limit: int | Unset = 50,
    offset: int | None | Unset = 0,
    x_appian_api_version: str,
) -> ErrorResponse | ReportList | None:
    """List all reports

     Returns a paginated list of reports. Use query parameters to filter by name
    or backing record type. Use expand to include sub-resource details.

    Args:
        name (str | Unset):
        record_type_appian_id (str | Unset):
        business_process_appian_id (str | Unset):
        expand (str | Unset):
        limit (int | Unset):  Default: 50.
        offset (int | None | Unset):  Default: 0.
        x_appian_api_version (str):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | ReportList
    """

    return (
        await asyncio_detailed(
            client=client,
            name=name,
            record_type_appian_id=record_type_appian_id,
            business_process_appian_id=business_process_appian_id,
            expand=expand,
            limit=limit,
            offset=offset,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
