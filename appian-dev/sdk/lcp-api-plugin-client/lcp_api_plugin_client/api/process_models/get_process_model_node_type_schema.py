from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.node_type_schema import NodeTypeSchema
from ...types import UNSET, Response, Unset


def _get_kwargs(
    type_: str,
    *,
    reference_uuid: str | Unset = UNSET,
    form_interface_uuid: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["referenceUuid"] = reference_uuid

    params["formInterfaceUuid"] = form_interface_uuid

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/process-models/node-types/{type_}".format(
            type_=quote(str(type_), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | NodeTypeSchema | None:
    if response.status_code == 200:
        response_200 = NodeTypeSchema.from_dict(response.json())

        return response_200

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | NodeTypeSchema]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    type_: str,
    *,
    client: AuthenticatedClient | Client,
    reference_uuid: str | Unset = UNSET,
    form_interface_uuid: str | Unset = UNSET,
) -> Response[Any | NodeTypeSchema]:
    """Get node type schema

     Returns the parameter schema for a specific node type, including
    inputs, outputs, and assignment mode. Accepts optional referenceUuid
    and formInterfaceUuid for schema enrichment.

    Args:
        type_ (str):
        reference_uuid (str | Unset):
        form_interface_uuid (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | NodeTypeSchema]
    """

    kwargs = _get_kwargs(
        type_=type_,
        reference_uuid=reference_uuid,
        form_interface_uuid=form_interface_uuid,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    type_: str,
    *,
    client: AuthenticatedClient | Client,
    reference_uuid: str | Unset = UNSET,
    form_interface_uuid: str | Unset = UNSET,
) -> Any | NodeTypeSchema | None:
    """Get node type schema

     Returns the parameter schema for a specific node type, including
    inputs, outputs, and assignment mode. Accepts optional referenceUuid
    and formInterfaceUuid for schema enrichment.

    Args:
        type_ (str):
        reference_uuid (str | Unset):
        form_interface_uuid (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | NodeTypeSchema
    """

    return sync_detailed(
        type_=type_,
        client=client,
        reference_uuid=reference_uuid,
        form_interface_uuid=form_interface_uuid,
    ).parsed


async def asyncio_detailed(
    type_: str,
    *,
    client: AuthenticatedClient | Client,
    reference_uuid: str | Unset = UNSET,
    form_interface_uuid: str | Unset = UNSET,
) -> Response[Any | NodeTypeSchema]:
    """Get node type schema

     Returns the parameter schema for a specific node type, including
    inputs, outputs, and assignment mode. Accepts optional referenceUuid
    and formInterfaceUuid for schema enrichment.

    Args:
        type_ (str):
        reference_uuid (str | Unset):
        form_interface_uuid (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | NodeTypeSchema]
    """

    kwargs = _get_kwargs(
        type_=type_,
        reference_uuid=reference_uuid,
        form_interface_uuid=form_interface_uuid,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    type_: str,
    *,
    client: AuthenticatedClient | Client,
    reference_uuid: str | Unset = UNSET,
    form_interface_uuid: str | Unset = UNSET,
) -> Any | NodeTypeSchema | None:
    """Get node type schema

     Returns the parameter schema for a specific node type, including
    inputs, outputs, and assignment mode. Accepts optional referenceUuid
    and formInterfaceUuid for schema enrichment.

    Args:
        type_ (str):
        reference_uuid (str | Unset):
        form_interface_uuid (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | NodeTypeSchema
    """

    return (
        await asyncio_detailed(
            type_=type_,
            client=client,
            reference_uuid=reference_uuid,
            form_interface_uuid=form_interface_uuid,
        )
    ).parsed
