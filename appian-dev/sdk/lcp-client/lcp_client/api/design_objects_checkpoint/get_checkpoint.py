from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.checkpoint_detail_response import CheckpointDetailResponse
from ...models.error_response import ErrorResponse
from ...types import Response


def _get_kwargs(
    uuid: UUID,
    *,
    x_appian_api_version: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["X-Appian-Api-Version"] = x_appian_api_version

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/design-objects/checkpoint/{uuid}".format(
            uuid=quote(str(uuid), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> CheckpointDetailResponse | ErrorResponse | None:
    if response.status_code == 200:
        response_200 = CheckpointDetailResponse.from_dict(response.json())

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
) -> Response[CheckpointDetailResponse | ErrorResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    uuid: UUID,
    *,
    client: AuthenticatedClient,
    x_appian_api_version: str,
) -> Response[CheckpointDetailResponse | ErrorResponse]:
    """Get checkpoint details

     Returns the current state of a checkpoint, including its status, the list of
    checkpointed objects, and per-object health indicators.

    For each object in the checkpoint, the response includes:
    - The version ID that was recorded at checkpoint time
    - The object's current version ID (allowing detection of concurrent modifications)
    - Whether the object has been modified since the checkpoint was created
    - Who modified the object (if it was modified by a different caller)
    - Whether the object still exists or was deleted

    This endpoint is useful for determining whether a restore is needed, and which
    specific objects have diverged from their checkpointed state.

    Args:
        uuid (UUID):
        x_appian_api_version (str):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CheckpointDetailResponse | ErrorResponse]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        x_appian_api_version=x_appian_api_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    uuid: UUID,
    *,
    client: AuthenticatedClient,
    x_appian_api_version: str,
) -> CheckpointDetailResponse | ErrorResponse | None:
    """Get checkpoint details

     Returns the current state of a checkpoint, including its status, the list of
    checkpointed objects, and per-object health indicators.

    For each object in the checkpoint, the response includes:
    - The version ID that was recorded at checkpoint time
    - The object's current version ID (allowing detection of concurrent modifications)
    - Whether the object has been modified since the checkpoint was created
    - Who modified the object (if it was modified by a different caller)
    - Whether the object still exists or was deleted

    This endpoint is useful for determining whether a restore is needed, and which
    specific objects have diverged from their checkpointed state.

    Args:
        uuid (UUID):
        x_appian_api_version (str):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CheckpointDetailResponse | ErrorResponse
    """

    return sync_detailed(
        uuid=uuid,
        client=client,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    uuid: UUID,
    *,
    client: AuthenticatedClient,
    x_appian_api_version: str,
) -> Response[CheckpointDetailResponse | ErrorResponse]:
    """Get checkpoint details

     Returns the current state of a checkpoint, including its status, the list of
    checkpointed objects, and per-object health indicators.

    For each object in the checkpoint, the response includes:
    - The version ID that was recorded at checkpoint time
    - The object's current version ID (allowing detection of concurrent modifications)
    - Whether the object has been modified since the checkpoint was created
    - Who modified the object (if it was modified by a different caller)
    - Whether the object still exists or was deleted

    This endpoint is useful for determining whether a restore is needed, and which
    specific objects have diverged from their checkpointed state.

    Args:
        uuid (UUID):
        x_appian_api_version (str):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CheckpointDetailResponse | ErrorResponse]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        x_appian_api_version=x_appian_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    uuid: UUID,
    *,
    client: AuthenticatedClient,
    x_appian_api_version: str,
) -> CheckpointDetailResponse | ErrorResponse | None:
    """Get checkpoint details

     Returns the current state of a checkpoint, including its status, the list of
    checkpointed objects, and per-object health indicators.

    For each object in the checkpoint, the response includes:
    - The version ID that was recorded at checkpoint time
    - The object's current version ID (allowing detection of concurrent modifications)
    - Whether the object has been modified since the checkpoint was created
    - Who modified the object (if it was modified by a different caller)
    - Whether the object still exists or was deleted

    This endpoint is useful for determining whether a restore is needed, and which
    specific objects have diverged from their checkpointed state.

    Args:
        uuid (UUID):
        x_appian_api_version (str):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CheckpointDetailResponse | ErrorResponse
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            client=client,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
