from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.business_process import BusinessProcess
from ...models.create_business_process_request import CreateBusinessProcessRequest
from ...models.error_response import ErrorResponse
from ...types import Response


def _get_kwargs(
    *,
    body: CreateBusinessProcessRequest,
    x_appian_api_version: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["X-Appian-Api-Version"] = x_appian_api_version

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/design-objects/business-processes",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> BusinessProcess | ErrorResponse | None:
    if response.status_code == 201:
        response_201 = BusinessProcess.from_dict(response.json())

        return response_201

    if response.status_code == 400:
        response_400 = ErrorResponse.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = ErrorResponse.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = ErrorResponse.from_dict(response.json())

        return response_403

    if response.status_code == 409:
        response_409 = ErrorResponse.from_dict(response.json())

        return response_409

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[BusinessProcess | ErrorResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: CreateBusinessProcessRequest,
    x_appian_api_version: str,
) -> Response[BusinessProcess | ErrorResponse]:
    """Create a new business process

     Create a business process with a name and both CASE and EVENT datasets.
    Each dataset must include a root record type UUID and enough field mappings
    to establish all the required semantics, e.g. CASE_ID. Filters and sync
    schedule can be configured afterward via sub-resource endpoints. The security
    of the new business process will grant "business_process_administrator" and
    "mining_process_analyst" privileges to the caller.

    Args:
        x_appian_api_version (str):  Example: 2026-01-08.
        body (CreateBusinessProcessRequest): Schema for creating a new business process. Requires
            a name and both CASE
            and EVENT datasets with valid field mappings. Filters and sync schedule
            can be configured afterward via sub-resource endpoints.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BusinessProcess | ErrorResponse]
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
    body: CreateBusinessProcessRequest,
    x_appian_api_version: str,
) -> BusinessProcess | ErrorResponse | None:
    """Create a new business process

     Create a business process with a name and both CASE and EVENT datasets.
    Each dataset must include a root record type UUID and enough field mappings
    to establish all the required semantics, e.g. CASE_ID. Filters and sync
    schedule can be configured afterward via sub-resource endpoints. The security
    of the new business process will grant "business_process_administrator" and
    "mining_process_analyst" privileges to the caller.

    Args:
        x_appian_api_version (str):  Example: 2026-01-08.
        body (CreateBusinessProcessRequest): Schema for creating a new business process. Requires
            a name and both CASE
            and EVENT datasets with valid field mappings. Filters and sync schedule
            can be configured afterward via sub-resource endpoints.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BusinessProcess | ErrorResponse
    """

    return sync_detailed(
        client=client,
        body=body,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: CreateBusinessProcessRequest,
    x_appian_api_version: str,
) -> Response[BusinessProcess | ErrorResponse]:
    """Create a new business process

     Create a business process with a name and both CASE and EVENT datasets.
    Each dataset must include a root record type UUID and enough field mappings
    to establish all the required semantics, e.g. CASE_ID. Filters and sync
    schedule can be configured afterward via sub-resource endpoints. The security
    of the new business process will grant "business_process_administrator" and
    "mining_process_analyst" privileges to the caller.

    Args:
        x_appian_api_version (str):  Example: 2026-01-08.
        body (CreateBusinessProcessRequest): Schema for creating a new business process. Requires
            a name and both CASE
            and EVENT datasets with valid field mappings. Filters and sync schedule
            can be configured afterward via sub-resource endpoints.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BusinessProcess | ErrorResponse]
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
    body: CreateBusinessProcessRequest,
    x_appian_api_version: str,
) -> BusinessProcess | ErrorResponse | None:
    """Create a new business process

     Create a business process with a name and both CASE and EVENT datasets.
    Each dataset must include a root record type UUID and enough field mappings
    to establish all the required semantics, e.g. CASE_ID. Filters and sync
    schedule can be configured afterward via sub-resource endpoints. The security
    of the new business process will grant "business_process_administrator" and
    "mining_process_analyst" privileges to the caller.

    Args:
        x_appian_api_version (str):  Example: 2026-01-08.
        body (CreateBusinessProcessRequest): Schema for creating a new business process. Requires
            a name and both CASE
            and EVENT datasets with valid field mappings. Filters and sync schedule
            can be configured afterward via sub-resource endpoints.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BusinessProcess | ErrorResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
