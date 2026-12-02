from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.process_model import ProcessModel
from ...types import UNSET, Response, Unset


def _get_kwargs(
    appian_id: str,
    *,
    expand: str | Unset = UNSET,
    x_appian_api_version: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["X-Appian-Api-Version"] = x_appian_api_version

    params: dict[str, Any] = {}

    params["expand"] = expand

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/design-objects/process-models/{appian_id}".format(
            appian_id=quote(str(appian_id), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | ProcessModel | None:
    if response.status_code == 200:
        response_200 = ProcessModel.from_dict(response.json())

        return response_200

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
) -> Response[ErrorResponse | ProcessModel]:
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
    expand: str | Unset = UNSET,
    x_appian_api_version: str,
) -> Response[ErrorResponse | ProcessModel]:
    """Get a process model by Appian ID

     Retrieve a process model's metadata. Use `?expand=variables` to include
    the process model's input and output variable definitions.

    Args:
        appian_id (str):
        expand (str | Unset):
        x_appian_api_version (str):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | ProcessModel]
    """

    kwargs = _get_kwargs(
        appian_id=appian_id,
        expand=expand,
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
    expand: str | Unset = UNSET,
    x_appian_api_version: str,
) -> ErrorResponse | ProcessModel | None:
    """Get a process model by Appian ID

     Retrieve a process model's metadata. Use `?expand=variables` to include
    the process model's input and output variable definitions.

    Args:
        appian_id (str):
        expand (str | Unset):
        x_appian_api_version (str):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | ProcessModel
    """

    return sync_detailed(
        appian_id=appian_id,
        client=client,
        expand=expand,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    appian_id: str,
    *,
    client: AuthenticatedClient,
    expand: str | Unset = UNSET,
    x_appian_api_version: str,
) -> Response[ErrorResponse | ProcessModel]:
    """Get a process model by Appian ID

     Retrieve a process model's metadata. Use `?expand=variables` to include
    the process model's input and output variable definitions.

    Args:
        appian_id (str):
        expand (str | Unset):
        x_appian_api_version (str):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | ProcessModel]
    """

    kwargs = _get_kwargs(
        appian_id=appian_id,
        expand=expand,
        x_appian_api_version=x_appian_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    appian_id: str,
    *,
    client: AuthenticatedClient,
    expand: str | Unset = UNSET,
    x_appian_api_version: str,
) -> ErrorResponse | ProcessModel | None:
    """Get a process model by Appian ID

     Retrieve a process model's metadata. Use `?expand=variables` to include
    the process model's input and output variable definitions.

    Args:
        appian_id (str):
        expand (str | Unset):
        x_appian_api_version (str):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | ProcessModel
    """

    return (
        await asyncio_detailed(
            appian_id=appian_id,
            client=client,
            expand=expand,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
