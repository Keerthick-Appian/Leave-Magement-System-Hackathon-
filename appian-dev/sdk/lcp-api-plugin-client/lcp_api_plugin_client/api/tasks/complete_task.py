from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.complete_task_request import CompleteTaskRequest
from ...models.complete_task_response import CompleteTaskResponse
from ...models.error import Error
from ...types import UNSET, Response, Unset


def _get_kwargs(
    task_id: int,
    *,
    body: CompleteTaskRequest | Unset = UNSET,
    x_appian_api_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_appian_api_version, Unset):
        headers["X-Appian-Api-Version"] = x_appian_api_version

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/tasks/{task_id}/complete".format(
            task_id=quote(str(task_id), safe=""),
        ),
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> CompleteTaskResponse | Error | None:
    if response.status_code == 200:
        response_200 = CompleteTaskResponse.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())

        return response_404

    if response.status_code == 409:
        response_409 = Error.from_dict(response.json())

        return response_409

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[CompleteTaskResponse | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    task_id: int,
    *,
    client: AuthenticatedClient | Client,
    body: CompleteTaskRequest | Unset = UNSET,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[CompleteTaskResponse | Error]:
    """Complete a task

     Completes an Appian task by ID, optionally passing input variable values.
    If the task is in ASSIGNED state, it will be automatically accepted before completing.

    **Implementation**: Backed by TaskHandler.completeTask()

    Args:
        task_id (int):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (CompleteTaskRequest | Unset): Request body for completing a task with optional input
            values.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CompleteTaskResponse | Error]
    """

    kwargs = _get_kwargs(
        task_id=task_id,
        body=body,
        x_appian_api_version=x_appian_api_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    task_id: int,
    *,
    client: AuthenticatedClient | Client,
    body: CompleteTaskRequest | Unset = UNSET,
    x_appian_api_version: str | Unset = UNSET,
) -> CompleteTaskResponse | Error | None:
    """Complete a task

     Completes an Appian task by ID, optionally passing input variable values.
    If the task is in ASSIGNED state, it will be automatically accepted before completing.

    **Implementation**: Backed by TaskHandler.completeTask()

    Args:
        task_id (int):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (CompleteTaskRequest | Unset): Request body for completing a task with optional input
            values.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CompleteTaskResponse | Error
    """

    return sync_detailed(
        task_id=task_id,
        client=client,
        body=body,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    task_id: int,
    *,
    client: AuthenticatedClient | Client,
    body: CompleteTaskRequest | Unset = UNSET,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[CompleteTaskResponse | Error]:
    """Complete a task

     Completes an Appian task by ID, optionally passing input variable values.
    If the task is in ASSIGNED state, it will be automatically accepted before completing.

    **Implementation**: Backed by TaskHandler.completeTask()

    Args:
        task_id (int):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (CompleteTaskRequest | Unset): Request body for completing a task with optional input
            values.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CompleteTaskResponse | Error]
    """

    kwargs = _get_kwargs(
        task_id=task_id,
        body=body,
        x_appian_api_version=x_appian_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    task_id: int,
    *,
    client: AuthenticatedClient | Client,
    body: CompleteTaskRequest | Unset = UNSET,
    x_appian_api_version: str | Unset = UNSET,
) -> CompleteTaskResponse | Error | None:
    """Complete a task

     Completes an Appian task by ID, optionally passing input variable values.
    If the task is in ASSIGNED state, it will be automatically accepted before completing.

    **Implementation**: Backed by TaskHandler.completeTask()

    Args:
        task_id (int):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (CompleteTaskRequest | Unset): Request body for completing a task with optional input
            values.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CompleteTaskResponse | Error
    """

    return (
        await asyncio_detailed(
            task_id=task_id,
            client=client,
            body=body,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
