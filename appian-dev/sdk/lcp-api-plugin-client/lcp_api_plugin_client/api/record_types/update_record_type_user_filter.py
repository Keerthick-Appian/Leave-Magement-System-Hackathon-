from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.update_user_filter_request import UpdateUserFilterRequest
from ...models.user_filter import UserFilter
from ...types import UNSET, Response, Unset


def _get_kwargs(
    uuid: str,
    filter_uuid: str,
    *,
    body: UpdateUserFilterRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_appian_api_version, Unset):
        headers["X-Appian-Api-Version"] = x_appian_api_version

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/record-types/{uuid}/user-filters/{filter_uuid}".format(
            uuid=quote(str(uuid), safe=""),
            filter_uuid=quote(str(filter_uuid), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | Error | UserFilter | None:
    if response.status_code == 200:
        response_200 = UserFilter.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 403:
        response_403 = cast(Any, None)
        return response_403

    if response.status_code == 422:
        response_422 = Error.from_dict(response.json())

        return response_422

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | Error | UserFilter]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    uuid: str,
    filter_uuid: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateUserFilterRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Any | Error | UserFilter]:
    """Update a user filter on a record type

    Args:
        uuid (str):
        filter_uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (UpdateUserFilterRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error | UserFilter]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        filter_uuid=filter_uuid,
        body=body,
        x_appian_api_version=x_appian_api_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    uuid: str,
    filter_uuid: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateUserFilterRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Any | Error | UserFilter | None:
    """Update a user filter on a record type

    Args:
        uuid (str):
        filter_uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (UpdateUserFilterRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error | UserFilter
    """

    return sync_detailed(
        uuid=uuid,
        filter_uuid=filter_uuid,
        client=client,
        body=body,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    uuid: str,
    filter_uuid: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateUserFilterRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Any | Error | UserFilter]:
    """Update a user filter on a record type

    Args:
        uuid (str):
        filter_uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (UpdateUserFilterRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error | UserFilter]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        filter_uuid=filter_uuid,
        body=body,
        x_appian_api_version=x_appian_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    uuid: str,
    filter_uuid: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateUserFilterRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Any | Error | UserFilter | None:
    """Update a user filter on a record type

    Args:
        uuid (str):
        filter_uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (UpdateUserFilterRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error | UserFilter
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            filter_uuid=filter_uuid,
            client=client,
            body=body,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
