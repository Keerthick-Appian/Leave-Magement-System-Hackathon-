from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.process_history_response import ProcessHistoryResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    process_id: int,
    *,
    min_timestamp: int | Unset = UNSET,
    max_timestamp: int | Unset = UNSET,
    locale: str | Unset = UNSET,
    max_json_byte_size: int | Unset = UNSET,
    x_appian_api_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_appian_api_version, Unset):
        headers["X-Appian-Api-Version"] = x_appian_api_version

    params: dict[str, Any] = {}

    params["minTimestamp"] = min_timestamp

    params["maxTimestamp"] = max_timestamp

    params["locale"] = locale

    params["maxJsonByteSize"] = max_json_byte_size

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/processes/{process_id}/history".format(
            process_id=quote(str(process_id), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | ProcessHistoryResponse | None:
    if response.status_code == 200:
        response_200 = ProcessHistoryResponse.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())

        return response_404

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())

        return response_500

    if response.status_code == 502:
        response_502 = Error.from_dict(response.json())

        return response_502

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | ProcessHistoryResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    process_id: int,
    *,
    client: AuthenticatedClient | Client,
    min_timestamp: int | Unset = UNSET,
    max_timestamp: int | Unset = UNSET,
    locale: str | Unset = UNSET,
    max_json_byte_size: int | Unset = UNSET,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | ProcessHistoryResponse]:
    """Read one process's audit history

     Returns the ordered stream of process-variable, process-property and task-property assignments the
    engine recorded while the process ran.

    This is a log of *values*, not of nodes. There are no node events: an unattended script task leaves
    only its `pv!` writes behind, and the nearest thing to a node identity anywhere in the stream is
    `tp!startedIn`, which names the node a *task* started in.

    Every row reports a complete value. Where the engine recorded a partial one — a set of diffs against
    the previous value for the same `dom!key` — it is folded here, and the row carries `wasPartial:
    true` so the fact is not lost. A client folding these itself would have to reimplement Appian's diff
    algebra.

    **An empty `rows` is not evidence of an empty run.** When history is unavailable the engine's reader
    returns zero rows and no error, which is byte-for-byte what a process that genuinely wrote nothing
    returns. Check `diagnostics.recordingDisabled`, `diagnostics.readTimedOut` and
    `diagnostics.errorCount` before drawing any conclusion from a short response; if
    `diagnostics.pendingInAuditLog` is true the history is still being written and re-reading will
    return more.

    **To take a value out of a run and use it, read `expression`, not `value`.** Each row reports its
    value three ways: `value` as rendered, `storage` in its storage form, and `expression` as an Appian
    expression that re-evaluates to it. Only the third survives the trip — the rendered form of a map
    erases the difference between Text, Date, Date and Time and User inside it, and a record row's
    `typeId` is a number this site minted. A client assembling a parameter set for a later run, on this
    site or another, wants `expression`.

    Args:
        process_id (int):
        min_timestamp (int | Unset):
        max_timestamp (int | Unset):
        locale (str | Unset):
        max_json_byte_size (int | Unset):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ProcessHistoryResponse]
    """

    kwargs = _get_kwargs(
        process_id=process_id,
        min_timestamp=min_timestamp,
        max_timestamp=max_timestamp,
        locale=locale,
        max_json_byte_size=max_json_byte_size,
        x_appian_api_version=x_appian_api_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    process_id: int,
    *,
    client: AuthenticatedClient | Client,
    min_timestamp: int | Unset = UNSET,
    max_timestamp: int | Unset = UNSET,
    locale: str | Unset = UNSET,
    max_json_byte_size: int | Unset = UNSET,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | ProcessHistoryResponse | None:
    """Read one process's audit history

     Returns the ordered stream of process-variable, process-property and task-property assignments the
    engine recorded while the process ran.

    This is a log of *values*, not of nodes. There are no node events: an unattended script task leaves
    only its `pv!` writes behind, and the nearest thing to a node identity anywhere in the stream is
    `tp!startedIn`, which names the node a *task* started in.

    Every row reports a complete value. Where the engine recorded a partial one — a set of diffs against
    the previous value for the same `dom!key` — it is folded here, and the row carries `wasPartial:
    true` so the fact is not lost. A client folding these itself would have to reimplement Appian's diff
    algebra.

    **An empty `rows` is not evidence of an empty run.** When history is unavailable the engine's reader
    returns zero rows and no error, which is byte-for-byte what a process that genuinely wrote nothing
    returns. Check `diagnostics.recordingDisabled`, `diagnostics.readTimedOut` and
    `diagnostics.errorCount` before drawing any conclusion from a short response; if
    `diagnostics.pendingInAuditLog` is true the history is still being written and re-reading will
    return more.

    **To take a value out of a run and use it, read `expression`, not `value`.** Each row reports its
    value three ways: `value` as rendered, `storage` in its storage form, and `expression` as an Appian
    expression that re-evaluates to it. Only the third survives the trip — the rendered form of a map
    erases the difference between Text, Date, Date and Time and User inside it, and a record row's
    `typeId` is a number this site minted. A client assembling a parameter set for a later run, on this
    site or another, wants `expression`.

    Args:
        process_id (int):
        min_timestamp (int | Unset):
        max_timestamp (int | Unset):
        locale (str | Unset):
        max_json_byte_size (int | Unset):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ProcessHistoryResponse
    """

    return sync_detailed(
        process_id=process_id,
        client=client,
        min_timestamp=min_timestamp,
        max_timestamp=max_timestamp,
        locale=locale,
        max_json_byte_size=max_json_byte_size,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    process_id: int,
    *,
    client: AuthenticatedClient | Client,
    min_timestamp: int | Unset = UNSET,
    max_timestamp: int | Unset = UNSET,
    locale: str | Unset = UNSET,
    max_json_byte_size: int | Unset = UNSET,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | ProcessHistoryResponse]:
    """Read one process's audit history

     Returns the ordered stream of process-variable, process-property and task-property assignments the
    engine recorded while the process ran.

    This is a log of *values*, not of nodes. There are no node events: an unattended script task leaves
    only its `pv!` writes behind, and the nearest thing to a node identity anywhere in the stream is
    `tp!startedIn`, which names the node a *task* started in.

    Every row reports a complete value. Where the engine recorded a partial one — a set of diffs against
    the previous value for the same `dom!key` — it is folded here, and the row carries `wasPartial:
    true` so the fact is not lost. A client folding these itself would have to reimplement Appian's diff
    algebra.

    **An empty `rows` is not evidence of an empty run.** When history is unavailable the engine's reader
    returns zero rows and no error, which is byte-for-byte what a process that genuinely wrote nothing
    returns. Check `diagnostics.recordingDisabled`, `diagnostics.readTimedOut` and
    `diagnostics.errorCount` before drawing any conclusion from a short response; if
    `diagnostics.pendingInAuditLog` is true the history is still being written and re-reading will
    return more.

    **To take a value out of a run and use it, read `expression`, not `value`.** Each row reports its
    value three ways: `value` as rendered, `storage` in its storage form, and `expression` as an Appian
    expression that re-evaluates to it. Only the third survives the trip — the rendered form of a map
    erases the difference between Text, Date, Date and Time and User inside it, and a record row's
    `typeId` is a number this site minted. A client assembling a parameter set for a later run, on this
    site or another, wants `expression`.

    Args:
        process_id (int):
        min_timestamp (int | Unset):
        max_timestamp (int | Unset):
        locale (str | Unset):
        max_json_byte_size (int | Unset):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ProcessHistoryResponse]
    """

    kwargs = _get_kwargs(
        process_id=process_id,
        min_timestamp=min_timestamp,
        max_timestamp=max_timestamp,
        locale=locale,
        max_json_byte_size=max_json_byte_size,
        x_appian_api_version=x_appian_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    process_id: int,
    *,
    client: AuthenticatedClient | Client,
    min_timestamp: int | Unset = UNSET,
    max_timestamp: int | Unset = UNSET,
    locale: str | Unset = UNSET,
    max_json_byte_size: int | Unset = UNSET,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | ProcessHistoryResponse | None:
    """Read one process's audit history

     Returns the ordered stream of process-variable, process-property and task-property assignments the
    engine recorded while the process ran.

    This is a log of *values*, not of nodes. There are no node events: an unattended script task leaves
    only its `pv!` writes behind, and the nearest thing to a node identity anywhere in the stream is
    `tp!startedIn`, which names the node a *task* started in.

    Every row reports a complete value. Where the engine recorded a partial one — a set of diffs against
    the previous value for the same `dom!key` — it is folded here, and the row carries `wasPartial:
    true` so the fact is not lost. A client folding these itself would have to reimplement Appian's diff
    algebra.

    **An empty `rows` is not evidence of an empty run.** When history is unavailable the engine's reader
    returns zero rows and no error, which is byte-for-byte what a process that genuinely wrote nothing
    returns. Check `diagnostics.recordingDisabled`, `diagnostics.readTimedOut` and
    `diagnostics.errorCount` before drawing any conclusion from a short response; if
    `diagnostics.pendingInAuditLog` is true the history is still being written and re-reading will
    return more.

    **To take a value out of a run and use it, read `expression`, not `value`.** Each row reports its
    value three ways: `value` as rendered, `storage` in its storage form, and `expression` as an Appian
    expression that re-evaluates to it. Only the third survives the trip — the rendered form of a map
    erases the difference between Text, Date, Date and Time and User inside it, and a record row's
    `typeId` is a number this site minted. A client assembling a parameter set for a later run, on this
    site or another, wants `expression`.

    Args:
        process_id (int):
        min_timestamp (int | Unset):
        max_timestamp (int | Unset):
        locale (str | Unset):
        max_json_byte_size (int | Unset):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ProcessHistoryResponse
    """

    return (
        await asyncio_detailed(
            process_id=process_id,
            client=client,
            min_timestamp=min_timestamp,
            max_timestamp=max_timestamp,
            locale=locale,
            max_json_byte_size=max_json_byte_size,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
