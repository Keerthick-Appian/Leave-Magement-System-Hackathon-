from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.checkpoint_created_response import CheckpointCreatedResponse
from ...models.create_checkpoint_request import CreateCheckpointRequest
from ...models.error_response import ErrorResponse
from ...types import Response


def _get_kwargs(
    *,
    body: CreateCheckpointRequest,
    x_appian_api_version: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["X-Appian-Api-Version"] = x_appian_api_version

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/design-objects/checkpoint",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> CheckpointCreatedResponse | ErrorResponse | None:
    if response.status_code == 201:
        response_201 = CheckpointCreatedResponse.from_dict(response.json())

        return response_201

    if response.status_code == 400:
        response_400 = ErrorResponse.from_dict(response.json())

        return response_400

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
) -> Response[CheckpointCreatedResponse | ErrorResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: CreateCheckpointRequest,
    x_appian_api_version: str,
) -> Response[CheckpointCreatedResponse | ErrorResponse]:
    """Create a checkpoint

     Creates a checkpoint for the specified design objects, recording their current
    version IDs.

    The checkpoint cannot include object types that lack version IDs (e.g., AI Skills).

    Args:
        x_appian_api_version (str):  Example: 2026-01-08.
        body (CreateCheckpointRequest): Request body for creating a checkpoint. Contains a list of
            design objects
            whose current version IDs should be recorded.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CheckpointCreatedResponse | ErrorResponse]
    """

    kwargs = _get_kwargs(
        body=body,
        x_appian_api_version=x_appian_api_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    body: CreateCheckpointRequest,
    x_appian_api_version: str,
) -> CheckpointCreatedResponse | ErrorResponse | None:
    """Create a checkpoint

     Creates a checkpoint for the specified design objects, recording their current
    version IDs.

    The checkpoint cannot include object types that lack version IDs (e.g., AI Skills).

    Args:
        x_appian_api_version (str):  Example: 2026-01-08.
        body (CreateCheckpointRequest): Request body for creating a checkpoint. Contains a list of
            design objects
            whose current version IDs should be recorded.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CheckpointCreatedResponse | ErrorResponse
    """

    return sync_detailed(
        client=client,
        body=body,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: CreateCheckpointRequest,
    x_appian_api_version: str,
) -> Response[CheckpointCreatedResponse | ErrorResponse]:
    """Create a checkpoint

     Creates a checkpoint for the specified design objects, recording their current
    version IDs.

    The checkpoint cannot include object types that lack version IDs (e.g., AI Skills).

    Args:
        x_appian_api_version (str):  Example: 2026-01-08.
        body (CreateCheckpointRequest): Request body for creating a checkpoint. Contains a list of
            design objects
            whose current version IDs should be recorded.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CheckpointCreatedResponse | ErrorResponse]
    """

    kwargs = _get_kwargs(
        body=body,
        x_appian_api_version=x_appian_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: CreateCheckpointRequest,
    x_appian_api_version: str,
) -> CheckpointCreatedResponse | ErrorResponse | None:
    """Create a checkpoint

     Creates a checkpoint for the specified design objects, recording their current
    version IDs.

    The checkpoint cannot include object types that lack version IDs (e.g., AI Skills).

    Args:
        x_appian_api_version (str):  Example: 2026-01-08.
        body (CreateCheckpointRequest): Request body for creating a checkpoint. Contains a list of
            design objects
            whose current version IDs should be recorded.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CheckpointCreatedResponse | ErrorResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
