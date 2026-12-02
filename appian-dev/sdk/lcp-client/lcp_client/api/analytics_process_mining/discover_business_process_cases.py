from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.discover_business_process_cases_sort import DiscoverBusinessProcessCasesSort
from ...models.error_response import ErrorResponse
from ...models.process_mining_cases_request import ProcessMiningCasesRequest
from ...models.process_mining_cases_response import ProcessMiningCasesResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    appian_id: str,
    *,
    body: ProcessMiningCasesRequest,
    sort: DiscoverBusinessProcessCasesSort | Unset = DiscoverBusinessProcessCasesSort.VALUE_0,
    limit: int | Unset = 50,
    offset: int | Unset = 0,
    x_appian_api_version: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["X-Appian-Api-Version"] = x_appian_api_version

    params: dict[str, Any] = {}

    json_sort: str | Unset = UNSET
    if not isinstance(sort, Unset):
        json_sort = sort.value

    params["sort"] = json_sort

    params["limit"] = limit

    params["offset"] = offset

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/analytics/business-processes/{appian_id}/discover-cases".format(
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
) -> ErrorResponse | ProcessMiningCasesResponse | None:
    if response.status_code == 200:
        response_200 = ProcessMiningCasesResponse.from_dict(response.json())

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

    if response.status_code == 503:
        response_503 = ErrorResponse.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ErrorResponse | ProcessMiningCasesResponse]:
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
    body: ProcessMiningCasesRequest,
    sort: DiscoverBusinessProcessCasesSort | Unset = DiscoverBusinessProcessCasesSort.VALUE_0,
    limit: int | Unset = 50,
    offset: int | Unset = 0,
    x_appian_api_version: str,
) -> Response[ErrorResponse | ProcessMiningCasesResponse]:
    """Discover cases

     Discover cases (process instances) matching the specified criteria.
    Supports pagination, sorting, and filtering.

    Returns 503 with Retry-After if compute engine is warming.

    Args:
        appian_id (str):
        sort (DiscoverBusinessProcessCasesSort | Unset):  Default:
            DiscoverBusinessProcessCasesSort.VALUE_0.
        limit (int | Unset):  Default: 50.
        offset (int | Unset):  Default: 0.
        x_appian_api_version (str):  Example: 2026-01-08.
        body (ProcessMiningCasesRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | ProcessMiningCasesResponse]
    """

    kwargs = _get_kwargs(
        appian_id=appian_id,
        body=body,
        sort=sort,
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
    body: ProcessMiningCasesRequest,
    sort: DiscoverBusinessProcessCasesSort | Unset = DiscoverBusinessProcessCasesSort.VALUE_0,
    limit: int | Unset = 50,
    offset: int | Unset = 0,
    x_appian_api_version: str,
) -> ErrorResponse | ProcessMiningCasesResponse | None:
    """Discover cases

     Discover cases (process instances) matching the specified criteria.
    Supports pagination, sorting, and filtering.

    Returns 503 with Retry-After if compute engine is warming.

    Args:
        appian_id (str):
        sort (DiscoverBusinessProcessCasesSort | Unset):  Default:
            DiscoverBusinessProcessCasesSort.VALUE_0.
        limit (int | Unset):  Default: 50.
        offset (int | Unset):  Default: 0.
        x_appian_api_version (str):  Example: 2026-01-08.
        body (ProcessMiningCasesRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | ProcessMiningCasesResponse
    """

    return sync_detailed(
        appian_id=appian_id,
        client=client,
        body=body,
        sort=sort,
        limit=limit,
        offset=offset,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    appian_id: str,
    *,
    client: AuthenticatedClient,
    body: ProcessMiningCasesRequest,
    sort: DiscoverBusinessProcessCasesSort | Unset = DiscoverBusinessProcessCasesSort.VALUE_0,
    limit: int | Unset = 50,
    offset: int | Unset = 0,
    x_appian_api_version: str,
) -> Response[ErrorResponse | ProcessMiningCasesResponse]:
    """Discover cases

     Discover cases (process instances) matching the specified criteria.
    Supports pagination, sorting, and filtering.

    Returns 503 with Retry-After if compute engine is warming.

    Args:
        appian_id (str):
        sort (DiscoverBusinessProcessCasesSort | Unset):  Default:
            DiscoverBusinessProcessCasesSort.VALUE_0.
        limit (int | Unset):  Default: 50.
        offset (int | Unset):  Default: 0.
        x_appian_api_version (str):  Example: 2026-01-08.
        body (ProcessMiningCasesRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | ProcessMiningCasesResponse]
    """

    kwargs = _get_kwargs(
        appian_id=appian_id,
        body=body,
        sort=sort,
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
    body: ProcessMiningCasesRequest,
    sort: DiscoverBusinessProcessCasesSort | Unset = DiscoverBusinessProcessCasesSort.VALUE_0,
    limit: int | Unset = 50,
    offset: int | Unset = 0,
    x_appian_api_version: str,
) -> ErrorResponse | ProcessMiningCasesResponse | None:
    """Discover cases

     Discover cases (process instances) matching the specified criteria.
    Supports pagination, sorting, and filtering.

    Returns 503 with Retry-After if compute engine is warming.

    Args:
        appian_id (str):
        sort (DiscoverBusinessProcessCasesSort | Unset):  Default:
            DiscoverBusinessProcessCasesSort.VALUE_0.
        limit (int | Unset):  Default: 50.
        offset (int | Unset):  Default: 0.
        x_appian_api_version (str):  Example: 2026-01-08.
        body (ProcessMiningCasesRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | ProcessMiningCasesResponse
    """

    return (
        await asyncio_detailed(
            appian_id=appian_id,
            client=client,
            body=body,
            sort=sort,
            limit=limit,
            offset=offset,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
