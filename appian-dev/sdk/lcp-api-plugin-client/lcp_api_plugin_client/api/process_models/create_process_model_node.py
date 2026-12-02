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
    *,
    body: ProcessModelNodeInput,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/process-models/{uuid}/nodes".format(
            uuid=quote(str(uuid), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | ProcessModelNodeInput | None:
    if response.status_code == 201:
        response_201 = ProcessModelNodeInput.from_dict(response.json())

        return response_201

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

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
    *,
    client: AuthenticatedClient | Client,
    body: ProcessModelNodeInput,
) -> Response[Error | ProcessModelNodeInput]:
    """Add a node to a process model

     Adds one node to an existing process model. A node's `connections` are **outgoing only**, so this
    endpoint cannot express the flow *into* the node it creates. A node that requires an incoming flow —
    an End event (`core.1`) — therefore cannot be added here and is rejected with a 400; use `PUT
    /process-models/{uuid}` to add the node and its incoming flow in one request. The request is atomic:
    a rejected node is not saved.

    Args:
        uuid (str):
        body (ProcessModelNodeInput): A node in a process model graph.

            The `type` field is a node type identifier. Use `listProcessModelNodeTypes`
            to discover available types and `getProcessModelNodeTypeSchema` to get the
            input/output schema for a specific type.

            Nodes are connected via an adjacency list: each node's `connections` array
            lists the IDs of nodes it has outgoing edges to.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ProcessModelNodeInput]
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
    body: ProcessModelNodeInput,
) -> Error | ProcessModelNodeInput | None:
    """Add a node to a process model

     Adds one node to an existing process model. A node's `connections` are **outgoing only**, so this
    endpoint cannot express the flow *into* the node it creates. A node that requires an incoming flow —
    an End event (`core.1`) — therefore cannot be added here and is rejected with a 400; use `PUT
    /process-models/{uuid}` to add the node and its incoming flow in one request. The request is atomic:
    a rejected node is not saved.

    Args:
        uuid (str):
        body (ProcessModelNodeInput): A node in a process model graph.

            The `type` field is a node type identifier. Use `listProcessModelNodeTypes`
            to discover available types and `getProcessModelNodeTypeSchema` to get the
            input/output schema for a specific type.

            Nodes are connected via an adjacency list: each node's `connections` array
            lists the IDs of nodes it has outgoing edges to.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ProcessModelNodeInput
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
    body: ProcessModelNodeInput,
) -> Response[Error | ProcessModelNodeInput]:
    """Add a node to a process model

     Adds one node to an existing process model. A node's `connections` are **outgoing only**, so this
    endpoint cannot express the flow *into* the node it creates. A node that requires an incoming flow —
    an End event (`core.1`) — therefore cannot be added here and is rejected with a 400; use `PUT
    /process-models/{uuid}` to add the node and its incoming flow in one request. The request is atomic:
    a rejected node is not saved.

    Args:
        uuid (str):
        body (ProcessModelNodeInput): A node in a process model graph.

            The `type` field is a node type identifier. Use `listProcessModelNodeTypes`
            to discover available types and `getProcessModelNodeTypeSchema` to get the
            input/output schema for a specific type.

            Nodes are connected via an adjacency list: each node's `connections` array
            lists the IDs of nodes it has outgoing edges to.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ProcessModelNodeInput]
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
    body: ProcessModelNodeInput,
) -> Error | ProcessModelNodeInput | None:
    """Add a node to a process model

     Adds one node to an existing process model. A node's `connections` are **outgoing only**, so this
    endpoint cannot express the flow *into* the node it creates. A node that requires an incoming flow —
    an End event (`core.1`) — therefore cannot be added here and is rejected with a 400; use `PUT
    /process-models/{uuid}` to add the node and its incoming flow in one request. The request is atomic:
    a rejected node is not saved.

    Args:
        uuid (str):
        body (ProcessModelNodeInput): A node in a process model graph.

            The `type` field is a node type identifier. Use `listProcessModelNodeTypes`
            to discover available types and `getProcessModelNodeTypeSchema` to get the
            input/output schema for a specific type.

            Nodes are connected via an adjacency list: each node's `connections` array
            lists the IDs of nodes it has outgoing edges to.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ProcessModelNodeInput
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            client=client,
            body=body,
        )
    ).parsed
