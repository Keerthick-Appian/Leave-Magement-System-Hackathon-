from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.add_objects_to_package_response_200 import AddObjectsToPackageResponse200
from ...models.error import Error
from ...models.package_objects_request import PackageObjectsRequest
from ...types import Response


def _get_kwargs(
    uuid: str,
    *,
    body: PackageObjectsRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/packages/{uuid}/objects".format(
            uuid=quote(str(uuid), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AddObjectsToPackageResponse200 | Error | None:
    if response.status_code == 200:
        response_200 = AddObjectsToPackageResponse200.from_dict(response.json())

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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[AddObjectsToPackageResponse200 | Error]:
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
    body: PackageObjectsRequest,
) -> Response[AddObjectsToPackageResponse200 | Error]:
    """Add objects to a package

     Objects are added to the package's application first, so a package never holds an object its
    application does not contain.

    Args:
        uuid (str):
        body (PackageObjectsRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AddObjectsToPackageResponse200 | Error]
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
    body: PackageObjectsRequest,
) -> AddObjectsToPackageResponse200 | Error | None:
    """Add objects to a package

     Objects are added to the package's application first, so a package never holds an object its
    application does not contain.

    Args:
        uuid (str):
        body (PackageObjectsRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AddObjectsToPackageResponse200 | Error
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
    body: PackageObjectsRequest,
) -> Response[AddObjectsToPackageResponse200 | Error]:
    """Add objects to a package

     Objects are added to the package's application first, so a package never holds an object its
    application does not contain.

    Args:
        uuid (str):
        body (PackageObjectsRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AddObjectsToPackageResponse200 | Error]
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
    body: PackageObjectsRequest,
) -> AddObjectsToPackageResponse200 | Error | None:
    """Add objects to a package

     Objects are added to the package's application first, so a package never holds an object its
    application does not contain.

    Args:
        uuid (str):
        body (PackageObjectsRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AddObjectsToPackageResponse200 | Error
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            client=client,
            body=body,
        )
    ).parsed
