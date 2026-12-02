from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.list_group_members_type import ListGroupMembersType
from ...models.paginated_group_member_list import PaginatedGroupMemberList
from ...types import UNSET, Response, Unset


def _get_kwargs(
    uuid: str,
    *,
    direct_only: bool | Unset = False,
    type_: ListGroupMembersType | Unset = ListGroupMembersType.ALL,
    limit: int | Unset = 50,
    offset: int | Unset = 0,
    x_appian_api_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_appian_api_version, Unset):
        headers["X-Appian-Api-Version"] = x_appian_api_version

    params: dict[str, Any] = {}

    params["directOnly"] = direct_only

    json_type_: str | Unset = UNSET
    if not isinstance(type_, Unset):
        json_type_ = type_.value

    params["type"] = json_type_

    params["limit"] = limit

    params["offset"] = offset

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/groups/{uuid}/members".format(
            uuid=quote(str(uuid), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | PaginatedGroupMemberList | None:
    if response.status_code == 200:
        response_200 = PaginatedGroupMemberList.from_dict(response.json())

        return response_200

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


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | PaginatedGroupMemberList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    uuid: str,
    *,
    client: AuthenticatedClient | Client,
    direct_only: bool | Unset = False,
    type_: ListGroupMembersType | Unset = ListGroupMembersType.ALL,
    limit: int | Unset = 50,
    offset: int | Unset = 0,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | PaginatedGroupMemberList]:
    """List group members

    Args:
        uuid (str):
        direct_only (bool | Unset):  Default: False.
        type_ (ListGroupMembersType | Unset):  Default: ListGroupMembersType.ALL.
        limit (int | Unset):  Default: 50.
        offset (int | Unset):  Default: 0.
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PaginatedGroupMemberList]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        direct_only=direct_only,
        type_=type_,
        limit=limit,
        offset=offset,
        x_appian_api_version=x_appian_api_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    uuid: str,
    *,
    client: AuthenticatedClient | Client,
    direct_only: bool | Unset = False,
    type_: ListGroupMembersType | Unset = ListGroupMembersType.ALL,
    limit: int | Unset = 50,
    offset: int | Unset = 0,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | PaginatedGroupMemberList | None:
    """List group members

    Args:
        uuid (str):
        direct_only (bool | Unset):  Default: False.
        type_ (ListGroupMembersType | Unset):  Default: ListGroupMembersType.ALL.
        limit (int | Unset):  Default: 50.
        offset (int | Unset):  Default: 0.
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PaginatedGroupMemberList
    """

    return sync_detailed(
        uuid=uuid,
        client=client,
        direct_only=direct_only,
        type_=type_,
        limit=limit,
        offset=offset,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    uuid: str,
    *,
    client: AuthenticatedClient | Client,
    direct_only: bool | Unset = False,
    type_: ListGroupMembersType | Unset = ListGroupMembersType.ALL,
    limit: int | Unset = 50,
    offset: int | Unset = 0,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | PaginatedGroupMemberList]:
    """List group members

    Args:
        uuid (str):
        direct_only (bool | Unset):  Default: False.
        type_ (ListGroupMembersType | Unset):  Default: ListGroupMembersType.ALL.
        limit (int | Unset):  Default: 50.
        offset (int | Unset):  Default: 0.
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PaginatedGroupMemberList]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        direct_only=direct_only,
        type_=type_,
        limit=limit,
        offset=offset,
        x_appian_api_version=x_appian_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    uuid: str,
    *,
    client: AuthenticatedClient | Client,
    direct_only: bool | Unset = False,
    type_: ListGroupMembersType | Unset = ListGroupMembersType.ALL,
    limit: int | Unset = 50,
    offset: int | Unset = 0,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | PaginatedGroupMemberList | None:
    """List group members

    Args:
        uuid (str):
        direct_only (bool | Unset):  Default: False.
        type_ (ListGroupMembersType | Unset):  Default: ListGroupMembersType.ALL.
        limit (int | Unset):  Default: 50.
        offset (int | Unset):  Default: 0.
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PaginatedGroupMemberList
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            client=client,
            direct_only=direct_only,
            type_=type_,
            limit=limit,
            offset=offset,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
