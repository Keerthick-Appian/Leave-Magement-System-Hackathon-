from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.list_processes_sort import ListProcessesSort
from ...models.process_list import ProcessList
from ...models.process_status import ProcessStatus
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    application_id: str | Unset = UNSET,
    status: ProcessStatus | Unset = UNSET,
    has_errors: bool | Unset = UNSET,
    sort: ListProcessesSort | Unset = ListProcessesSort.VALUE_0,
    limit: int | Unset = 50,
    offset: int | None | Unset = 0,
    x_appian_api_version: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["X-Appian-Api-Version"] = x_appian_api_version

    params: dict[str, Any] = {}

    params["applicationId"] = application_id

    json_status: str | Unset = UNSET
    if not isinstance(status, Unset):
        json_status = status.value

    params["status"] = json_status

    params["hasErrors"] = has_errors

    json_sort: str | Unset = UNSET
    if not isinstance(sort, Unset):
        json_sort = sort.value

    params["sort"] = json_sort

    params["limit"] = limit

    json_offset: int | None | Unset
    if isinstance(offset, Unset):
        json_offset = UNSET
    else:
        json_offset = offset
    params["offset"] = json_offset

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/runtime/processes",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | ProcessList | None:
    if response.status_code == 200:
        response_200 = ProcessList.from_dict(response.json())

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
) -> Response[ErrorResponse | ProcessList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    application_id: str | Unset = UNSET,
    status: ProcessStatus | Unset = UNSET,
    has_errors: bool | Unset = UNSET,
    sort: ListProcessesSort | Unset = ListProcessesSort.VALUE_0,
    limit: int | Unset = 50,
    offset: int | None | Unset = 0,
    x_appian_api_version: str,
) -> Response[ErrorResponse | ProcessList]:
    """List processes

     Lists process instances the caller can access, newest first. Optionally scoped to an application,
    filtered by status, or filtered to processes with unresolved errors.
    Only processes whose platform state maps to a ProcessStatus value are returned. Processes in other
    states — including deleted and archived instances — are excluded from both items and total.
    Use GET /runtime/processes/{id} for a process's variables and error detail.

    Args:
        application_id (str | Unset):
        status (ProcessStatus | Unset): Lifecycle state of a process instance. Values match the
            state names shown
            in the designer's process monitoring views.

            Whether a process has unresolved errors is independent of its state — a
            process can be completed, canceled, or stopped and still have errors. See
            the hasErrors field.

            - QUEUED              — Enqueued but not yet picked up for execution. Shown
                                    as "Queued". Distinguishes a process that has not
                                    started from one that has finished and had its data
                                    removed.
            - ACTIVE              — Executing. Shown as "Active". Replaces RUNNING from
                                    API versions 2026-07-17 and earlier.
            - TERMINATING         — Ending, but the end node has not completed. Shown as
                                    "Terminating" or "Active - Pending Cancel".
            - PAUSED              — Deliberately paused. Will not progress until
                                    resumed. Shown as "Paused".
            - PAUSED_BY_EXCEPTION — Paused by the engine because of an exception. Shown
                                    as "Paused by Exception". May resume once the cause
                                    is resolved. Replaces FAILED from API versions
                                    2026-07-17 and earlier.
            - COMPLETED           — Finished successfully. Shown as "Completed".
            - STOPPED             — Ended without completing and is no longer active.
                                    Shown as "Stopped".
            - CANCELED            — Cancelled and cannot be resumed. Shown as
                                    "Canceled". Also covers processes that ended
                                    because a parent process ended ("Unfinished").
                                    Replaces CANCELLED from API versions 2026-07-17
                                    and earlier.

            This list is not exhaustive of platform process states, and additional
            values may be introduced in future API versions. Clients SHOULD tolerate
            unknown values.
        has_errors (bool | Unset):
        sort (ListProcessesSort | Unset):  Default: ListProcessesSort.VALUE_0.
        limit (int | Unset):  Default: 50.
        offset (int | None | Unset):  Default: 0.
        x_appian_api_version (str):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | ProcessList]
    """

    kwargs = _get_kwargs(
        application_id=application_id,
        status=status,
        has_errors=has_errors,
        sort=sort,
        limit=limit,
        offset=offset,
        x_appian_api_version=x_appian_api_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    application_id: str | Unset = UNSET,
    status: ProcessStatus | Unset = UNSET,
    has_errors: bool | Unset = UNSET,
    sort: ListProcessesSort | Unset = ListProcessesSort.VALUE_0,
    limit: int | Unset = 50,
    offset: int | None | Unset = 0,
    x_appian_api_version: str,
) -> ErrorResponse | ProcessList | None:
    """List processes

     Lists process instances the caller can access, newest first. Optionally scoped to an application,
    filtered by status, or filtered to processes with unresolved errors.
    Only processes whose platform state maps to a ProcessStatus value are returned. Processes in other
    states — including deleted and archived instances — are excluded from both items and total.
    Use GET /runtime/processes/{id} for a process's variables and error detail.

    Args:
        application_id (str | Unset):
        status (ProcessStatus | Unset): Lifecycle state of a process instance. Values match the
            state names shown
            in the designer's process monitoring views.

            Whether a process has unresolved errors is independent of its state — a
            process can be completed, canceled, or stopped and still have errors. See
            the hasErrors field.

            - QUEUED              — Enqueued but not yet picked up for execution. Shown
                                    as "Queued". Distinguishes a process that has not
                                    started from one that has finished and had its data
                                    removed.
            - ACTIVE              — Executing. Shown as "Active". Replaces RUNNING from
                                    API versions 2026-07-17 and earlier.
            - TERMINATING         — Ending, but the end node has not completed. Shown as
                                    "Terminating" or "Active - Pending Cancel".
            - PAUSED              — Deliberately paused. Will not progress until
                                    resumed. Shown as "Paused".
            - PAUSED_BY_EXCEPTION — Paused by the engine because of an exception. Shown
                                    as "Paused by Exception". May resume once the cause
                                    is resolved. Replaces FAILED from API versions
                                    2026-07-17 and earlier.
            - COMPLETED           — Finished successfully. Shown as "Completed".
            - STOPPED             — Ended without completing and is no longer active.
                                    Shown as "Stopped".
            - CANCELED            — Cancelled and cannot be resumed. Shown as
                                    "Canceled". Also covers processes that ended
                                    because a parent process ended ("Unfinished").
                                    Replaces CANCELLED from API versions 2026-07-17
                                    and earlier.

            This list is not exhaustive of platform process states, and additional
            values may be introduced in future API versions. Clients SHOULD tolerate
            unknown values.
        has_errors (bool | Unset):
        sort (ListProcessesSort | Unset):  Default: ListProcessesSort.VALUE_0.
        limit (int | Unset):  Default: 50.
        offset (int | None | Unset):  Default: 0.
        x_appian_api_version (str):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | ProcessList
    """

    return sync_detailed(
        client=client,
        application_id=application_id,
        status=status,
        has_errors=has_errors,
        sort=sort,
        limit=limit,
        offset=offset,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    application_id: str | Unset = UNSET,
    status: ProcessStatus | Unset = UNSET,
    has_errors: bool | Unset = UNSET,
    sort: ListProcessesSort | Unset = ListProcessesSort.VALUE_0,
    limit: int | Unset = 50,
    offset: int | None | Unset = 0,
    x_appian_api_version: str,
) -> Response[ErrorResponse | ProcessList]:
    """List processes

     Lists process instances the caller can access, newest first. Optionally scoped to an application,
    filtered by status, or filtered to processes with unresolved errors.
    Only processes whose platform state maps to a ProcessStatus value are returned. Processes in other
    states — including deleted and archived instances — are excluded from both items and total.
    Use GET /runtime/processes/{id} for a process's variables and error detail.

    Args:
        application_id (str | Unset):
        status (ProcessStatus | Unset): Lifecycle state of a process instance. Values match the
            state names shown
            in the designer's process monitoring views.

            Whether a process has unresolved errors is independent of its state — a
            process can be completed, canceled, or stopped and still have errors. See
            the hasErrors field.

            - QUEUED              — Enqueued but not yet picked up for execution. Shown
                                    as "Queued". Distinguishes a process that has not
                                    started from one that has finished and had its data
                                    removed.
            - ACTIVE              — Executing. Shown as "Active". Replaces RUNNING from
                                    API versions 2026-07-17 and earlier.
            - TERMINATING         — Ending, but the end node has not completed. Shown as
                                    "Terminating" or "Active - Pending Cancel".
            - PAUSED              — Deliberately paused. Will not progress until
                                    resumed. Shown as "Paused".
            - PAUSED_BY_EXCEPTION — Paused by the engine because of an exception. Shown
                                    as "Paused by Exception". May resume once the cause
                                    is resolved. Replaces FAILED from API versions
                                    2026-07-17 and earlier.
            - COMPLETED           — Finished successfully. Shown as "Completed".
            - STOPPED             — Ended without completing and is no longer active.
                                    Shown as "Stopped".
            - CANCELED            — Cancelled and cannot be resumed. Shown as
                                    "Canceled". Also covers processes that ended
                                    because a parent process ended ("Unfinished").
                                    Replaces CANCELLED from API versions 2026-07-17
                                    and earlier.

            This list is not exhaustive of platform process states, and additional
            values may be introduced in future API versions. Clients SHOULD tolerate
            unknown values.
        has_errors (bool | Unset):
        sort (ListProcessesSort | Unset):  Default: ListProcessesSort.VALUE_0.
        limit (int | Unset):  Default: 50.
        offset (int | None | Unset):  Default: 0.
        x_appian_api_version (str):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | ProcessList]
    """

    kwargs = _get_kwargs(
        application_id=application_id,
        status=status,
        has_errors=has_errors,
        sort=sort,
        limit=limit,
        offset=offset,
        x_appian_api_version=x_appian_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    application_id: str | Unset = UNSET,
    status: ProcessStatus | Unset = UNSET,
    has_errors: bool | Unset = UNSET,
    sort: ListProcessesSort | Unset = ListProcessesSort.VALUE_0,
    limit: int | Unset = 50,
    offset: int | None | Unset = 0,
    x_appian_api_version: str,
) -> ErrorResponse | ProcessList | None:
    """List processes

     Lists process instances the caller can access, newest first. Optionally scoped to an application,
    filtered by status, or filtered to processes with unresolved errors.
    Only processes whose platform state maps to a ProcessStatus value are returned. Processes in other
    states — including deleted and archived instances — are excluded from both items and total.
    Use GET /runtime/processes/{id} for a process's variables and error detail.

    Args:
        application_id (str | Unset):
        status (ProcessStatus | Unset): Lifecycle state of a process instance. Values match the
            state names shown
            in the designer's process monitoring views.

            Whether a process has unresolved errors is independent of its state — a
            process can be completed, canceled, or stopped and still have errors. See
            the hasErrors field.

            - QUEUED              — Enqueued but not yet picked up for execution. Shown
                                    as "Queued". Distinguishes a process that has not
                                    started from one that has finished and had its data
                                    removed.
            - ACTIVE              — Executing. Shown as "Active". Replaces RUNNING from
                                    API versions 2026-07-17 and earlier.
            - TERMINATING         — Ending, but the end node has not completed. Shown as
                                    "Terminating" or "Active - Pending Cancel".
            - PAUSED              — Deliberately paused. Will not progress until
                                    resumed. Shown as "Paused".
            - PAUSED_BY_EXCEPTION — Paused by the engine because of an exception. Shown
                                    as "Paused by Exception". May resume once the cause
                                    is resolved. Replaces FAILED from API versions
                                    2026-07-17 and earlier.
            - COMPLETED           — Finished successfully. Shown as "Completed".
            - STOPPED             — Ended without completing and is no longer active.
                                    Shown as "Stopped".
            - CANCELED            — Cancelled and cannot be resumed. Shown as
                                    "Canceled". Also covers processes that ended
                                    because a parent process ended ("Unfinished").
                                    Replaces CANCELLED from API versions 2026-07-17
                                    and earlier.

            This list is not exhaustive of platform process states, and additional
            values may be introduced in future API versions. Clients SHOULD tolerate
            unknown values.
        has_errors (bool | Unset):
        sort (ListProcessesSort | Unset):  Default: ListProcessesSort.VALUE_0.
        limit (int | Unset):  Default: 50.
        offset (int | None | Unset):  Default: 0.
        x_appian_api_version (str):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | ProcessList
    """

    return (
        await asyncio_detailed(
            client=client,
            application_id=application_id,
            status=status,
            has_errors=has_errors,
            sort=sort,
            limit=limit,
            offset=offset,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
