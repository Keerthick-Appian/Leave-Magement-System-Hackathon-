from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.create_group_request import CreateGroupRequest
from ...models.error import Error
from ...models.group import Group
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: CreateGroupRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_appian_api_version, Unset):
        headers["X-Appian-Api-Version"] = x_appian_api_version

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/groups",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | Group | None:
    if response.status_code == 201:
        response_201 = Group.from_dict(response.json())

        return response_201

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | Group]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CreateGroupRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | Group]:
    """Create a new group

     Creates a new Appian group with the specified name and optional description. Groups are collections
    of users used for security and access control in Appian applications.

    If a parentGroupUuid is provided, the newly created group will be added as a member of the specified
    parent group.

    **Implementation**: Backed by GroupHandler.createGroup()

    **Note**: Group names must be unique. Attempting to create a group with a name that already exists
    will return a 400 error.

    Args:
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (CreateGroupRequest): Request body for creating a new group

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Group]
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
    client: AuthenticatedClient | Client,
    body: CreateGroupRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | Group | None:
    """Create a new group

     Creates a new Appian group with the specified name and optional description. Groups are collections
    of users used for security and access control in Appian applications.

    If a parentGroupUuid is provided, the newly created group will be added as a member of the specified
    parent group.

    **Implementation**: Backed by GroupHandler.createGroup()

    **Note**: Group names must be unique. Attempting to create a group with a name that already exists
    will return a 400 error.

    Args:
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (CreateGroupRequest): Request body for creating a new group

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Group
    """

    return sync_detailed(
        client=client,
        body=body,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CreateGroupRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | Group]:
    """Create a new group

     Creates a new Appian group with the specified name and optional description. Groups are collections
    of users used for security and access control in Appian applications.

    If a parentGroupUuid is provided, the newly created group will be added as a member of the specified
    parent group.

    **Implementation**: Backed by GroupHandler.createGroup()

    **Note**: Group names must be unique. Attempting to create a group with a name that already exists
    will return a 400 error.

    Args:
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (CreateGroupRequest): Request body for creating a new group

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Group]
    """

    kwargs = _get_kwargs(
        body=body,
        x_appian_api_version=x_appian_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: CreateGroupRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | Group | None:
    """Create a new group

     Creates a new Appian group with the specified name and optional description. Groups are collections
    of users used for security and access control in Appian applications.

    If a parentGroupUuid is provided, the newly created group will be added as a member of the specified
    parent group.

    **Implementation**: Backed by GroupHandler.createGroup()

    **Note**: Group names must be unique. Attempting to create a group with a name that already exists
    will return a 400 error.

    Args:
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (CreateGroupRequest): Request body for creating a new group

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Group
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
