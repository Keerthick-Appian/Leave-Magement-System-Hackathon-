from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.agent_design_object import AgentDesignObject
from ...models.error_response import ErrorResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    uuid: UUID,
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
        "url": "/design-objects/agents/{uuid}".format(
            uuid=quote(str(uuid), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AgentDesignObject | ErrorResponse | None:
    if response.status_code == 200:
        response_200 = AgentDesignObject.from_dict(response.json())

        return response_200

    if response.status_code == 401:
        response_401 = ErrorResponse.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = ErrorResponse.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = ErrorResponse.from_dict(response.json())

        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[AgentDesignObject | ErrorResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    uuid: UUID,
    *,
    client: AuthenticatedClient,
    expand: str | Unset = UNSET,
    x_appian_api_version: str,
) -> Response[AgentDesignObject | ErrorResponse]:
    """Get agent by UUID

     Retrieve an agent's configuration. By default, returns only core properties.
    Use the expand parameter to include nested resources like variables, tools, or test cases.

    Args:
        uuid (UUID):
        expand (str | Unset):
        x_appian_api_version (str):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentDesignObject | ErrorResponse]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        expand=expand,
        x_appian_api_version=x_appian_api_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    uuid: UUID,
    *,
    client: AuthenticatedClient,
    expand: str | Unset = UNSET,
    x_appian_api_version: str,
) -> AgentDesignObject | ErrorResponse | None:
    """Get agent by UUID

     Retrieve an agent's configuration. By default, returns only core properties.
    Use the expand parameter to include nested resources like variables, tools, or test cases.

    Args:
        uuid (UUID):
        expand (str | Unset):
        x_appian_api_version (str):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentDesignObject | ErrorResponse
    """

    return sync_detailed(
        uuid=uuid,
        client=client,
        expand=expand,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    uuid: UUID,
    *,
    client: AuthenticatedClient,
    expand: str | Unset = UNSET,
    x_appian_api_version: str,
) -> Response[AgentDesignObject | ErrorResponse]:
    """Get agent by UUID

     Retrieve an agent's configuration. By default, returns only core properties.
    Use the expand parameter to include nested resources like variables, tools, or test cases.

    Args:
        uuid (UUID):
        expand (str | Unset):
        x_appian_api_version (str):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentDesignObject | ErrorResponse]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        expand=expand,
        x_appian_api_version=x_appian_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    uuid: UUID,
    *,
    client: AuthenticatedClient,
    expand: str | Unset = UNSET,
    x_appian_api_version: str,
) -> AgentDesignObject | ErrorResponse | None:
    """Get agent by UUID

     Retrieve an agent's configuration. By default, returns only core properties.
    Use the expand parameter to include nested resources like variables, tools, or test cases.

    Args:
        uuid (UUID):
        expand (str | Unset):
        x_appian_api_version (str):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentDesignObject | ErrorResponse
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            client=client,
            expand=expand,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
