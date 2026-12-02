from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.checkpoint_restore_response import CheckpointRestoreResponse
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
        "method": "post",
        "url": "/design-objects/checkpoint/{uuid}/restore".format(
            uuid=quote(str(uuid), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> CheckpointRestoreResponse | ErrorResponse | None:
    if response.status_code == 200:
        response_200 = CheckpointRestoreResponse.from_dict(response.json())

        return response_200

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
) -> Response[CheckpointRestoreResponse | ErrorResponse]:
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
) -> Response[CheckpointRestoreResponse | ErrorResponse]:
    """Restore objects from a checkpoint

     Reverts each object to the version recorded at checkpoint time via save-as.
    This is a best-effort operation — partial success is possible.

    Restore may fail for individual objects if:
    - The object no longer exists (was deleted)
    - The checkpointed version no longer exists (e.g., versions were deleted after the checkpoint was
    made)
    - The user has lost permissions on the object

    The response includes per-object status so the caller knows what succeeded
    and what failed.

    Args:
        uuid (UUID):
        x_appian_api_version (str):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CheckpointRestoreResponse | ErrorResponse]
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
) -> CheckpointRestoreResponse | ErrorResponse | None:
    """Restore objects from a checkpoint

     Reverts each object to the version recorded at checkpoint time via save-as.
    This is a best-effort operation — partial success is possible.

    Restore may fail for individual objects if:
    - The object no longer exists (was deleted)
    - The checkpointed version no longer exists (e.g., versions were deleted after the checkpoint was
    made)
    - The user has lost permissions on the object

    The response includes per-object status so the caller knows what succeeded
    and what failed.

    Args:
        uuid (UUID):
        x_appian_api_version (str):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CheckpointRestoreResponse | ErrorResponse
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
) -> Response[CheckpointRestoreResponse | ErrorResponse]:
    """Restore objects from a checkpoint

     Reverts each object to the version recorded at checkpoint time via save-as.
    This is a best-effort operation — partial success is possible.

    Restore may fail for individual objects if:
    - The object no longer exists (was deleted)
    - The checkpointed version no longer exists (e.g., versions were deleted after the checkpoint was
    made)
    - The user has lost permissions on the object

    The response includes per-object status so the caller knows what succeeded
    and what failed.

    Args:
        uuid (UUID):
        x_appian_api_version (str):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CheckpointRestoreResponse | ErrorResponse]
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
) -> CheckpointRestoreResponse | ErrorResponse | None:
    """Restore objects from a checkpoint

     Reverts each object to the version recorded at checkpoint time via save-as.
    This is a best-effort operation — partial success is possible.

    Restore may fail for individual objects if:
    - The object no longer exists (was deleted)
    - The checkpointed version no longer exists (e.g., versions were deleted after the checkpoint was
    made)
    - The user has lost permissions on the object

    The response includes per-object status so the caller knows what succeeded
    and what failed.

    Args:
        uuid (UUID):
        x_appian_api_version (str):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CheckpointRestoreResponse | ErrorResponse
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            client=client,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
