from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.add_db_script_request import AddDbScriptRequest
from ...models.add_db_script_to_package_response_201 import AddDbScriptToPackageResponse201
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    uuid: str,
    *,
    body: AddDbScriptRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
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
) -> AddDbScriptToPackageResponse201 | Error | None:
    if response.status_code == 201:
        response_201 = AddDbScriptToPackageResponse201.from_dict(response.json())

        return response_201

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
) -> Response[AddDbScriptToPackageResponse201 | Error]:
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
    body: AddDbScriptRequest,
) -> Response[AddDbScriptToPackageResponse201 | Error]:
    """Add a database script to a package

     Accepts raw SQL content, creates the backing document, and associates it with the package. The
    extension must be .sql or .ddl, and per-file and per-package size limits apply. The package's data
    source does not have to be set yet — it is only required before the package is deployed.

    Args:
        uuid (str):
        body (AddDbScriptRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AddDbScriptToPackageResponse201 | Error]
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
    body: AddDbScriptRequest,
) -> AddDbScriptToPackageResponse201 | Error | None:
    """Add a database script to a package

     Accepts raw SQL content, creates the backing document, and associates it with the package. The
    extension must be .sql or .ddl, and per-file and per-package size limits apply. The package's data
    source does not have to be set yet — it is only required before the package is deployed.

    Args:
        uuid (str):
        body (AddDbScriptRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AddDbScriptToPackageResponse201 | Error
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
    body: AddDbScriptRequest,
) -> Response[AddDbScriptToPackageResponse201 | Error]:
    """Add a database script to a package

     Accepts raw SQL content, creates the backing document, and associates it with the package. The
    extension must be .sql or .ddl, and per-file and per-package size limits apply. The package's data
    source does not have to be set yet — it is only required before the package is deployed.

    Args:
        uuid (str):
        body (AddDbScriptRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AddDbScriptToPackageResponse201 | Error]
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
    body: AddDbScriptRequest,
) -> AddDbScriptToPackageResponse201 | Error | None:
    """Add a database script to a package

     Accepts raw SQL content, creates the backing document, and associates it with the package. The
    extension must be .sql or .ddl, and per-file and per-package size limits apply. The package's data
    source does not have to be set yet — it is only required before the package is deployed.

    Args:
        uuid (str):
        body (AddDbScriptRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AddDbScriptToPackageResponse201 | Error
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            client=client,
            body=body,
        )
    ).parsed
