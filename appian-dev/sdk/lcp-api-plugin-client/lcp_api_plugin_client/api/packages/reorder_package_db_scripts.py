from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.reorder_db_scripts_request import ReorderDbScriptsRequest
from ...models.reorder_package_db_scripts_response_200 import ReorderPackageDbScriptsResponse200
from ...types import Response


def _get_kwargs(
    uuid: str,
    *,
    body: ReorderDbScriptsRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/packages/{uuid}/db-scripts".format(
            uuid=quote(str(uuid), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | ReorderPackageDbScriptsResponse200 | None:
    if response.status_code == 200:
        response_200 = ReorderPackageDbScriptsResponse200.from_dict(response.json())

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

    if response.status_code == 409:
        response_409 = Error.from_dict(response.json())

        return response_409

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | ReorderPackageDbScriptsResponse200]:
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
    body: ReorderDbScriptsRequest,
) -> Response[Error | ReorderPackageDbScriptsResponse200]:
    """Reorder database scripts in a package

     Provide the complete list of script document IDs in the desired execution order. Must contain
    exactly the same IDs as currently in the package.

    Args:
        uuid (str):
        body (ReorderDbScriptsRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ReorderPackageDbScriptsResponse200]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    uuid: str,
    *,
    client: AuthenticatedClient | Client,
    body: ReorderDbScriptsRequest,
) -> Error | ReorderPackageDbScriptsResponse200 | None:
    """Reorder database scripts in a package

     Provide the complete list of script document IDs in the desired execution order. Must contain
    exactly the same IDs as currently in the package.

    Args:
        uuid (str):
        body (ReorderDbScriptsRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ReorderPackageDbScriptsResponse200
    """

    return sync_detailed(
        uuid=uuid,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    uuid: str,
    *,
    client: AuthenticatedClient | Client,
    body: ReorderDbScriptsRequest,
) -> Response[Error | ReorderPackageDbScriptsResponse200]:
    """Reorder database scripts in a package

     Provide the complete list of script document IDs in the desired execution order. Must contain
    exactly the same IDs as currently in the package.

    Args:
        uuid (str):
        body (ReorderDbScriptsRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ReorderPackageDbScriptsResponse200]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    uuid: str,
    *,
    client: AuthenticatedClient | Client,
    body: ReorderDbScriptsRequest,
) -> Error | ReorderPackageDbScriptsResponse200 | None:
    """Reorder database scripts in a package

     Provide the complete list of script document IDs in the desired execution order. Must contain
    exactly the same IDs as currently in the package.

    Args:
        uuid (str):
        body (ReorderDbScriptsRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ReorderPackageDbScriptsResponse200
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            client=client,
            body=body,
        )
    ).parsed
