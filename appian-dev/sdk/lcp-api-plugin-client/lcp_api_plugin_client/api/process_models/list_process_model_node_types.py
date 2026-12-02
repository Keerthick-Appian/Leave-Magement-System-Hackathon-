from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.list_process_model_node_types_include import ListProcessModelNodeTypesInclude
from ...models.list_process_model_node_types_response_200 import ListProcessModelNodeTypesResponse200
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    include: ListProcessModelNodeTypesInclude | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_include: str | Unset = UNSET
    if not isinstance(include, Unset):
        json_include = include.value

    params["include"] = json_include

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/process-models/node-types",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ListProcessModelNodeTypesResponse200 | None:
    if response.status_code == 200:
        response_200 = ListProcessModelNodeTypesResponse200.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ListProcessModelNodeTypesResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    include: ListProcessModelNodeTypesInclude | Unset = UNSET,
) -> Response[ListProcessModelNodeTypesResponse200]:
    """List available node types

     Returns all available process model node types from the palette,
    including both built-in and plugin-provided smart services.

    Args:
        include (ListProcessModelNodeTypesInclude | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListProcessModelNodeTypesResponse200]
    """

    kwargs = _get_kwargs(
        include=include,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    include: ListProcessModelNodeTypesInclude | Unset = UNSET,
) -> ListProcessModelNodeTypesResponse200 | None:
    """List available node types

     Returns all available process model node types from the palette,
    including both built-in and plugin-provided smart services.

    Args:
        include (ListProcessModelNodeTypesInclude | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListProcessModelNodeTypesResponse200
    """

    return sync_detailed(
        client=client,
        include=include,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    include: ListProcessModelNodeTypesInclude | Unset = UNSET,
) -> Response[ListProcessModelNodeTypesResponse200]:
    """List available node types

     Returns all available process model node types from the palette,
    including both built-in and plugin-provided smart services.

    Args:
        include (ListProcessModelNodeTypesInclude | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListProcessModelNodeTypesResponse200]
    """

    kwargs = _get_kwargs(
        include=include,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    include: ListProcessModelNodeTypesInclude | Unset = UNSET,
) -> ListProcessModelNodeTypesResponse200 | None:
    """List available node types

     Returns all available process model node types from the palette,
    including both built-in and plugin-provided smart services.

    Args:
        include (ListProcessModelNodeTypesInclude | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListProcessModelNodeTypesResponse200
    """

    return (
        await asyncio_detailed(
            client=client,
            include=include,
        )
    ).parsed
