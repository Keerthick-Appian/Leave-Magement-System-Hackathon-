from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.process_model_node_input import ProcessModelNodeInput
from ...types import Response


def _get_kwargs(
    uuid: str,
    node_id: int,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/process-models/{uuid}/nodes/{node_id}".format(
            uuid=quote(str(uuid), safe=""),
            node_id=quote(str(node_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | ProcessModelNodeInput | None:
    if response.status_code == 200:
        response_200 = ProcessModelNodeInput.from_dict(response.json())

        return response_200

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())

        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | ProcessModelNodeInput]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    uuid: str,
    node_id: int,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | ProcessModelNodeInput]:
    """Get a single node

    Args:
        uuid (str):
        node_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ProcessModelNodeInput]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        node_id=node_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    uuid: str,
    node_id: int,
    *,
    client: AuthenticatedClient | Client,
) -> Error | ProcessModelNodeInput | None:
    """Get a single node

    Args:
        uuid (str):
        node_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ProcessModelNodeInput
    """

    return sync_detailed(
        uuid=uuid,
        node_id=node_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    uuid: str,
    node_id: int,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | ProcessModelNodeInput]:
    """Get a single node

    Args:
        uuid (str):
        node_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ProcessModelNodeInput]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        node_id=node_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    uuid: str,
    node_id: int,
    *,
    client: AuthenticatedClient | Client,
) -> Error | ProcessModelNodeInput | None:
    """Get a single node

    Args:
        uuid (str):
        node_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ProcessModelNodeInput
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            node_id=node_id,
            client=client,
        )
    ).parsed
