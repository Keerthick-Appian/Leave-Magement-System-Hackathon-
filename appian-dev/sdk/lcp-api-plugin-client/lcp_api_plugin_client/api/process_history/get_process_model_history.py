from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.process_model_history_response import ProcessModelHistoryResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    uuid: str,
    *,
    process_ids: str | Unset = UNSET,
    subprocesses: bool | Unset = False,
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

    params["processIds"] = process_ids

    params["subprocesses"] = subprocesses

    params["minTimestamp"] = min_timestamp

    params["maxTimestamp"] = max_timestamp

    params["locale"] = locale

    params["maxJsonByteSize"] = max_json_byte_size

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/process-models/{uuid}/history".format(
            uuid=quote(str(uuid), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | ProcessModelHistoryResponse | None:
    if response.status_code == 200:
        response_200 = ProcessModelHistoryResponse.from_dict(response.json())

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
) -> Response[Error | ProcessModelHistoryResponse]:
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
    process_ids: str | Unset = UNSET,
    subprocesses: bool | Unset = False,
    min_timestamp: int | Unset = UNSET,
    max_timestamp: int | Unset = UNSET,
    locale: str | Unset = UNSET,
    max_json_byte_size: int | Unset = UNSET,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | ProcessModelHistoryResponse]:
    """Read the history of every process started from one process model

     As GET /processes/{processId}/history, for all of a model's processes at once.

    `order` is per process, so rows from different processes interleave and the ordering across them is
    not meaningful — group by `processId` first. The partial fold is keyed per process for the same
    reason.

    `diagnostics.locations` reports where each process's history lives, individually: one disabled
    process among ten readable ones makes the response partly ungradeable, and a single flag over the
    set would either hide that or condemn the nine.

    Args:
        uuid (str):
        process_ids (str | Unset):
        subprocesses (bool | Unset):  Default: False.
        min_timestamp (int | Unset):
        max_timestamp (int | Unset):
        locale (str | Unset):
        max_json_byte_size (int | Unset):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ProcessModelHistoryResponse]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        process_ids=process_ids,
        subprocesses=subprocesses,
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
    uuid: str,
    *,
    client: AuthenticatedClient | Client,
    process_ids: str | Unset = UNSET,
    subprocesses: bool | Unset = False,
    min_timestamp: int | Unset = UNSET,
    max_timestamp: int | Unset = UNSET,
    locale: str | Unset = UNSET,
    max_json_byte_size: int | Unset = UNSET,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | ProcessModelHistoryResponse | None:
    """Read the history of every process started from one process model

     As GET /processes/{processId}/history, for all of a model's processes at once.

    `order` is per process, so rows from different processes interleave and the ordering across them is
    not meaningful — group by `processId` first. The partial fold is keyed per process for the same
    reason.

    `diagnostics.locations` reports where each process's history lives, individually: one disabled
    process among ten readable ones makes the response partly ungradeable, and a single flag over the
    set would either hide that or condemn the nine.

    Args:
        uuid (str):
        process_ids (str | Unset):
        subprocesses (bool | Unset):  Default: False.
        min_timestamp (int | Unset):
        max_timestamp (int | Unset):
        locale (str | Unset):
        max_json_byte_size (int | Unset):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ProcessModelHistoryResponse
    """

    return sync_detailed(
        uuid=uuid,
        client=client,
        process_ids=process_ids,
        subprocesses=subprocesses,
        min_timestamp=min_timestamp,
        max_timestamp=max_timestamp,
        locale=locale,
        max_json_byte_size=max_json_byte_size,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    uuid: str,
    *,
    client: AuthenticatedClient | Client,
    process_ids: str | Unset = UNSET,
    subprocesses: bool | Unset = False,
    min_timestamp: int | Unset = UNSET,
    max_timestamp: int | Unset = UNSET,
    locale: str | Unset = UNSET,
    max_json_byte_size: int | Unset = UNSET,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | ProcessModelHistoryResponse]:
    """Read the history of every process started from one process model

     As GET /processes/{processId}/history, for all of a model's processes at once.

    `order` is per process, so rows from different processes interleave and the ordering across them is
    not meaningful — group by `processId` first. The partial fold is keyed per process for the same
    reason.

    `diagnostics.locations` reports where each process's history lives, individually: one disabled
    process among ten readable ones makes the response partly ungradeable, and a single flag over the
    set would either hide that or condemn the nine.

    Args:
        uuid (str):
        process_ids (str | Unset):
        subprocesses (bool | Unset):  Default: False.
        min_timestamp (int | Unset):
        max_timestamp (int | Unset):
        locale (str | Unset):
        max_json_byte_size (int | Unset):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ProcessModelHistoryResponse]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        process_ids=process_ids,
        subprocesses=subprocesses,
        min_timestamp=min_timestamp,
        max_timestamp=max_timestamp,
        locale=locale,
        max_json_byte_size=max_json_byte_size,
        x_appian_api_version=x_appian_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    uuid: str,
    *,
    client: AuthenticatedClient | Client,
    process_ids: str | Unset = UNSET,
    subprocesses: bool | Unset = False,
    min_timestamp: int | Unset = UNSET,
    max_timestamp: int | Unset = UNSET,
    locale: str | Unset = UNSET,
    max_json_byte_size: int | Unset = UNSET,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | ProcessModelHistoryResponse | None:
    """Read the history of every process started from one process model

     As GET /processes/{processId}/history, for all of a model's processes at once.

    `order` is per process, so rows from different processes interleave and the ordering across them is
    not meaningful — group by `processId` first. The partial fold is keyed per process for the same
    reason.

    `diagnostics.locations` reports where each process's history lives, individually: one disabled
    process among ten readable ones makes the response partly ungradeable, and a single flag over the
    set would either hide that or condemn the nine.

    Args:
        uuid (str):
        process_ids (str | Unset):
        subprocesses (bool | Unset):  Default: False.
        min_timestamp (int | Unset):
        max_timestamp (int | Unset):
        locale (str | Unset):
        max_json_byte_size (int | Unset):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ProcessModelHistoryResponse
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            client=client,
            process_ids=process_ids,
            subprocesses=subprocesses,
            min_timestamp=min_timestamp,
            max_timestamp=max_timestamp,
            locale=locale,
            max_json_byte_size=max_json_byte_size,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
