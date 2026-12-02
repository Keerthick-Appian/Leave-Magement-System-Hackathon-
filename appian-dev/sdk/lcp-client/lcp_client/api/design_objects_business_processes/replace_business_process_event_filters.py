from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.business_process_filter_set import BusinessProcessFilterSet
from ...models.error_response import ErrorResponse
from ...types import Response


def _get_kwargs(
    appian_id: str,
    *,
    body: BusinessProcessFilterSet,
    x_appian_api_version: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["X-Appian-Api-Version"] = x_appian_api_version

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/design-objects/business-processes/{appian_id}/event-filters".format(
            appian_id=quote(str(appian_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> BusinessProcessFilterSet | ErrorResponse | None:
    if response.status_code == 200:
        response_200 = BusinessProcessFilterSet.from_dict(response.json())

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
) -> Response[BusinessProcessFilterSet | ErrorResponse]:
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
    body: BusinessProcessFilterSet,
    x_appian_api_version: str,
) -> Response[BusinessProcessFilterSet | ErrorResponse]:
    """Replace all EVENT filters

     Full replacement of the EVENT dataset's filter configuration, including the filter combination mode.
    Requires Data Steward access to the record types used in the process.

    Args:
        appian_id (str):
        x_appian_api_version (str):  Example: 2026-01-08.
        body (BusinessProcessFilterSet): A complete filter configuration for a dataset, including
            the combination
            mode and the list of filters.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BusinessProcessFilterSet | ErrorResponse]
    """

    kwargs = _get_kwargs(
        appian_id=appian_id,
        body=body,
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
    body: BusinessProcessFilterSet,
    x_appian_api_version: str,
) -> BusinessProcessFilterSet | ErrorResponse | None:
    """Replace all EVENT filters

     Full replacement of the EVENT dataset's filter configuration, including the filter combination mode.
    Requires Data Steward access to the record types used in the process.

    Args:
        appian_id (str):
        x_appian_api_version (str):  Example: 2026-01-08.
        body (BusinessProcessFilterSet): A complete filter configuration for a dataset, including
            the combination
            mode and the list of filters.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BusinessProcessFilterSet | ErrorResponse
    """

    return sync_detailed(
        appian_id=appian_id,
        client=client,
        body=body,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    appian_id: str,
    *,
    client: AuthenticatedClient,
    body: BusinessProcessFilterSet,
    x_appian_api_version: str,
) -> Response[BusinessProcessFilterSet | ErrorResponse]:
    """Replace all EVENT filters

     Full replacement of the EVENT dataset's filter configuration, including the filter combination mode.
    Requires Data Steward access to the record types used in the process.

    Args:
        appian_id (str):
        x_appian_api_version (str):  Example: 2026-01-08.
        body (BusinessProcessFilterSet): A complete filter configuration for a dataset, including
            the combination
            mode and the list of filters.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BusinessProcessFilterSet | ErrorResponse]
    """

    kwargs = _get_kwargs(
        appian_id=appian_id,
        body=body,
        x_appian_api_version=x_appian_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    appian_id: str,
    *,
    client: AuthenticatedClient,
    body: BusinessProcessFilterSet,
    x_appian_api_version: str,
) -> BusinessProcessFilterSet | ErrorResponse | None:
    """Replace all EVENT filters

     Full replacement of the EVENT dataset's filter configuration, including the filter combination mode.
    Requires Data Steward access to the record types used in the process.

    Args:
        appian_id (str):
        x_appian_api_version (str):  Example: 2026-01-08.
        body (BusinessProcessFilterSet): A complete filter configuration for a dataset, including
            the combination
            mode and the list of filters.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BusinessProcessFilterSet | ErrorResponse
    """

    return (
        await asyncio_detailed(
            appian_id=appian_id,
            client=client,
            body=body,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
