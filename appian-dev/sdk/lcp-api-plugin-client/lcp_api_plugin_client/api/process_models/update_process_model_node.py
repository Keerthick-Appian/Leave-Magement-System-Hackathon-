from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.process_model_node_input import ProcessModelNodeInput
from ...models.update_process_model_node_request import UpdateProcessModelNodeRequest
from ...types import Response


def _get_kwargs(
    uuid: str,
    node_id: int,
    *,
    body: UpdateProcessModelNodeRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/process-models/{uuid}/nodes/{node_id}".format(
            uuid=quote(str(uuid), safe=""),
            node_id=quote(str(node_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | ProcessModelNodeInput | None:
    if response.status_code == 200:
        response_200 = ProcessModelNodeInput.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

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
    body: UpdateProcessModelNodeRequest,
) -> Response[Error | ProcessModelNodeInput]:
    """Update a node (tab-level partial replace)

     Only provided top-level fields are changed. Omitted fields are preserved. Provided fields are fully
    replaced (e.g. providing `data` replaces the entire data section). `type` and `id` cannot be
    changed. An explicit `multipleInstance: null` turns Multiple Node Instances off, which omitting the
    field does not.

    Args:
        uuid (str):
        node_id (int):
        body (UpdateProcessModelNodeRequest): Request body for updating a node. Only provided
            fields are changed;
            omitted fields are preserved. type and id cannot be changed.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ProcessModelNodeInput]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        node_id=node_id,
        body=body,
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
    body: UpdateProcessModelNodeRequest,
) -> Error | ProcessModelNodeInput | None:
    """Update a node (tab-level partial replace)

     Only provided top-level fields are changed. Omitted fields are preserved. Provided fields are fully
    replaced (e.g. providing `data` replaces the entire data section). `type` and `id` cannot be
    changed. An explicit `multipleInstance: null` turns Multiple Node Instances off, which omitting the
    field does not.

    Args:
        uuid (str):
        node_id (int):
        body (UpdateProcessModelNodeRequest): Request body for updating a node. Only provided
            fields are changed;
            omitted fields are preserved. type and id cannot be changed.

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
        body=body,
    ).parsed


async def asyncio_detailed(
    uuid: str,
    node_id: int,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateProcessModelNodeRequest,
) -> Response[Error | ProcessModelNodeInput]:
    """Update a node (tab-level partial replace)

     Only provided top-level fields are changed. Omitted fields are preserved. Provided fields are fully
    replaced (e.g. providing `data` replaces the entire data section). `type` and `id` cannot be
    changed. An explicit `multipleInstance: null` turns Multiple Node Instances off, which omitting the
    field does not.

    Args:
        uuid (str):
        node_id (int):
        body (UpdateProcessModelNodeRequest): Request body for updating a node. Only provided
            fields are changed;
            omitted fields are preserved. type and id cannot be changed.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ProcessModelNodeInput]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        node_id=node_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    uuid: str,
    node_id: int,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateProcessModelNodeRequest,
) -> Error | ProcessModelNodeInput | None:
    """Update a node (tab-level partial replace)

     Only provided top-level fields are changed. Omitted fields are preserved. Provided fields are fully
    replaced (e.g. providing `data` replaces the entire data section). `type` and `id` cannot be
    changed. An explicit `multipleInstance: null` turns Multiple Node Instances off, which omitting the
    field does not.

    Args:
        uuid (str):
        node_id (int):
        body (UpdateProcessModelNodeRequest): Request body for updating a node. Only provided
            fields are changed;
            omitted fields are preserved. type and id cannot be changed.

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
            body=body,
        )
    ).parsed
