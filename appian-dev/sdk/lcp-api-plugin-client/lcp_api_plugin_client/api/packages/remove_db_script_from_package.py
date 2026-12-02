from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.remove_db_script_from_package_response_200 import RemoveDbScriptFromPackageResponse200
from ...types import Response


def _get_kwargs(
    uuid: str,
    script_doc_id: int,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/packages/{uuid}/db-scripts/{script_doc_id}".format(
            uuid=quote(str(uuid), safe=""),
            script_doc_id=quote(str(script_doc_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | RemoveDbScriptFromPackageResponse200 | None:
    if response.status_code == 200:
        response_200 = RemoveDbScriptFromPackageResponse200.from_dict(response.json())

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
) -> Response[Error | RemoveDbScriptFromPackageResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    uuid: str,
    script_doc_id: int,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | RemoveDbScriptFromPackageResponse200]:
    """Remove a database script from a package and delete its document

     The remaining scripts are renumbered so execution order stays contiguous.

    Args:
        uuid (str):
        script_doc_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RemoveDbScriptFromPackageResponse200]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        script_doc_id=script_doc_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    uuid: str,
    script_doc_id: int,
    *,
    client: AuthenticatedClient | Client,
) -> Error | RemoveDbScriptFromPackageResponse200 | None:
    """Remove a database script from a package and delete its document

     The remaining scripts are renumbered so execution order stays contiguous.

    Args:
        uuid (str):
        script_doc_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RemoveDbScriptFromPackageResponse200
    """

    return sync_detailed(
        uuid=uuid,
        script_doc_id=script_doc_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    uuid: str,
    script_doc_id: int,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | RemoveDbScriptFromPackageResponse200]:
    """Remove a database script from a package and delete its document

     The remaining scripts are renumbered so execution order stays contiguous.

    Args:
        uuid (str):
        script_doc_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RemoveDbScriptFromPackageResponse200]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        script_doc_id=script_doc_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    uuid: str,
    script_doc_id: int,
    *,
    client: AuthenticatedClient | Client,
) -> Error | RemoveDbScriptFromPackageResponse200 | None:
    """Remove a database script from a package and delete its document

     The remaining scripts are renumbered so execution order stays contiguous.

    Args:
        uuid (str):
        script_doc_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RemoveDbScriptFromPackageResponse200
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            script_doc_id=script_doc_id,
            client=client,
        )
    ).parsed
