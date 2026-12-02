from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.process_instance_details import ProcessInstanceDetails
from ...types import UNSET, Response, Unset


def _get_kwargs(
    process_id: int,
    *,
    x_appian_api_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_appian_api_version, Unset):
        headers["X-Appian-Api-Version"] = x_appian_api_version

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/processes/{process_id}".format(
            process_id=quote(str(process_id), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | ProcessInstanceDetails | None:
    if response.status_code == 200:
        response_200 = ProcessInstanceDetails.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())

        return response_404

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | ProcessInstanceDetails]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    process_id: int,
    *,
    client: AuthenticatedClient | Client,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | ProcessInstanceDetails]:
    """Get process instance details

     Retrieves full details of a single runtime process instance, including status, timing, priority,
    ownership, any current error, and runtime process-variable values.

    **Implementation**: Backed by ProcessHistoryHandler.getProcessInstance()

    Args:
        process_id (int):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ProcessInstanceDetails]
    """

    kwargs = _get_kwargs(
        process_id=process_id,
        x_appian_api_version=x_appian_api_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    process_id: int,
    *,
    client: AuthenticatedClient | Client,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | ProcessInstanceDetails | None:
    """Get process instance details

     Retrieves full details of a single runtime process instance, including status, timing, priority,
    ownership, any current error, and runtime process-variable values.

    **Implementation**: Backed by ProcessHistoryHandler.getProcessInstance()

    Args:
        process_id (int):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ProcessInstanceDetails
    """

    return sync_detailed(
        process_id=process_id,
        client=client,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    process_id: int,
    *,
    client: AuthenticatedClient | Client,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | ProcessInstanceDetails]:
    """Get process instance details

     Retrieves full details of a single runtime process instance, including status, timing, priority,
    ownership, any current error, and runtime process-variable values.

    **Implementation**: Backed by ProcessHistoryHandler.getProcessInstance()

    Args:
        process_id (int):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ProcessInstanceDetails]
    """

    kwargs = _get_kwargs(
        process_id=process_id,
        x_appian_api_version=x_appian_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    process_id: int,
    *,
    client: AuthenticatedClient | Client,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | ProcessInstanceDetails | None:
    """Get process instance details

     Retrieves full details of a single runtime process instance, including status, timing, priority,
    ownership, any current error, and runtime process-variable values.

    **Implementation**: Backed by ProcessHistoryHandler.getProcessInstance()

    Args:
        process_id (int):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ProcessInstanceDetails
    """

    return (
        await asyncio_detailed(
            process_id=process_id,
            client=client,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
