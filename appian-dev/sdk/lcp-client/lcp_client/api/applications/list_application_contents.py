from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.application_content_list import ApplicationContentList
from ...models.error_response import ErrorResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    application_id: str,
    *,
    object_type: str | Unset = UNSET,
    limit: int | Unset = 50,
    offset: int | None | Unset = 0,
    x_appian_api_version: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["X-Appian-Api-Version"] = x_appian_api_version

    params: dict[str, Any] = {}

    params["objectType"] = object_type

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
        "url": "/applications/{application_id}/contents".format(
            application_id=quote(str(application_id), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApplicationContentList | ErrorResponse | None:
    if response.status_code == 200:
        response_200 = ApplicationContentList.from_dict(response.json())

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
) -> Response[ApplicationContentList | ErrorResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    application_id: str,
    *,
    client: AuthenticatedClient,
    object_type: str | Unset = UNSET,
    limit: int | Unset = 50,
    offset: int | None | Unset = 0,
    x_appian_api_version: str,
) -> Response[ApplicationContentList | ErrorResponse]:
    """List contents of an application

     Returns a paginated list of all design objects that belong to this application.
    Optionally filter by object type.

    Args:
        application_id (str):
        object_type (str | Unset):
        limit (int | Unset):  Default: 50.
        offset (int | None | Unset):  Default: 0.
        x_appian_api_version (str):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApplicationContentList | ErrorResponse]
    """

    kwargs = _get_kwargs(
        application_id=application_id,
        object_type=object_type,
        limit=limit,
        offset=offset,
        x_appian_api_version=x_appian_api_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    application_id: str,
    *,
    client: AuthenticatedClient,
    object_type: str | Unset = UNSET,
    limit: int | Unset = 50,
    offset: int | None | Unset = 0,
    x_appian_api_version: str,
) -> ApplicationContentList | ErrorResponse | None:
    """List contents of an application

     Returns a paginated list of all design objects that belong to this application.
    Optionally filter by object type.

    Args:
        application_id (str):
        object_type (str | Unset):
        limit (int | Unset):  Default: 50.
        offset (int | None | Unset):  Default: 0.
        x_appian_api_version (str):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApplicationContentList | ErrorResponse
    """

    return sync_detailed(
        application_id=application_id,
        client=client,
        object_type=object_type,
        limit=limit,
        offset=offset,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    application_id: str,
    *,
    client: AuthenticatedClient,
    object_type: str | Unset = UNSET,
    limit: int | Unset = 50,
    offset: int | None | Unset = 0,
    x_appian_api_version: str,
) -> Response[ApplicationContentList | ErrorResponse]:
    """List contents of an application

     Returns a paginated list of all design objects that belong to this application.
    Optionally filter by object type.

    Args:
        application_id (str):
        object_type (str | Unset):
        limit (int | Unset):  Default: 50.
        offset (int | None | Unset):  Default: 0.
        x_appian_api_version (str):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApplicationContentList | ErrorResponse]
    """

    kwargs = _get_kwargs(
        application_id=application_id,
        object_type=object_type,
        limit=limit,
        offset=offset,
        x_appian_api_version=x_appian_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    application_id: str,
    *,
    client: AuthenticatedClient,
    object_type: str | Unset = UNSET,
    limit: int | Unset = 50,
    offset: int | None | Unset = 0,
    x_appian_api_version: str,
) -> ApplicationContentList | ErrorResponse | None:
    """List contents of an application

     Returns a paginated list of all design objects that belong to this application.
    Optionally filter by object type.

    Args:
        application_id (str):
        object_type (str | Unset):
        limit (int | Unset):  Default: 50.
        offset (int | None | Unset):  Default: 0.
        x_appian_api_version (str):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApplicationContentList | ErrorResponse
    """

    return (
        await asyncio_detailed(
            application_id=application_id,
            client=client,
            object_type=object_type,
            limit=limit,
            offset=offset,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
