from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.process_mining_aggregate_request import ProcessMiningAggregateRequest
from ...models.process_mining_aggregate_response import ProcessMiningAggregateResponse
from ...types import Response


def _get_kwargs(
    appian_id: str,
    *,
    body: ProcessMiningAggregateRequest,
    x_appian_api_version: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["X-Appian-Api-Version"] = x_appian_api_version

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/analytics/business-processes/{appian_id}/query-metrics".format(
            appian_id=quote(str(appian_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | ErrorResponse | ProcessMiningAggregateResponse | None:
    if response.status_code == 200:
        response_200 = ProcessMiningAggregateResponse.from_dict(response.json())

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

    if response.status_code == 429:
        response_429 = ErrorResponse.from_dict(response.json())

        return response_429

    if response.status_code == 503:
        response_503 = cast(Any, None)
        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | ErrorResponse | ProcessMiningAggregateResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    appian_id: str,
    *,
    client: AuthenticatedClient,
    body: ProcessMiningAggregateRequest,
    x_appian_api_version: str,
) -> Response[Any | ErrorResponse | ProcessMiningAggregateResponse]:
    """Query aggregated process mining data

     Execute one or more aggregation queries against the process mining event log
    for this business process. Returns metrics such as case counts, duration
    statistics, and activity frequencies.

    If the compute engine is not yet warm, returns 503 with
    a Retry-After header — the caller should re-submit the same request after
    the indicated interval.

    Args:
        appian_id (str):
        x_appian_api_version (str):  Example: 2026-01-08.
        body (ProcessMiningAggregateRequest): Contains one or more aggregation queries, each with
            scope, metrics, grouping, and filters.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ErrorResponse | ProcessMiningAggregateResponse]
    """

    kwargs = _get_kwargs(
        appian_id=appian_id,
        body=body,
        x_appian_api_version=x_appian_api_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    appian_id: str,
    *,
    client: AuthenticatedClient,
    body: ProcessMiningAggregateRequest,
    x_appian_api_version: str,
) -> Any | ErrorResponse | ProcessMiningAggregateResponse | None:
    """Query aggregated process mining data

     Execute one or more aggregation queries against the process mining event log
    for this business process. Returns metrics such as case counts, duration
    statistics, and activity frequencies.

    If the compute engine is not yet warm, returns 503 with
    a Retry-After header — the caller should re-submit the same request after
    the indicated interval.

    Args:
        appian_id (str):
        x_appian_api_version (str):  Example: 2026-01-08.
        body (ProcessMiningAggregateRequest): Contains one or more aggregation queries, each with
            scope, metrics, grouping, and filters.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ErrorResponse | ProcessMiningAggregateResponse
    """

    return sync_detailed(
        appian_id=appian_id,
        client=client,
        body=body,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    appian_id: str,
    *,
    client: AuthenticatedClient,
    body: ProcessMiningAggregateRequest,
    x_appian_api_version: str,
) -> Response[Any | ErrorResponse | ProcessMiningAggregateResponse]:
    """Query aggregated process mining data

     Execute one or more aggregation queries against the process mining event log
    for this business process. Returns metrics such as case counts, duration
    statistics, and activity frequencies.

    If the compute engine is not yet warm, returns 503 with
    a Retry-After header — the caller should re-submit the same request after
    the indicated interval.

    Args:
        appian_id (str):
        x_appian_api_version (str):  Example: 2026-01-08.
        body (ProcessMiningAggregateRequest): Contains one or more aggregation queries, each with
            scope, metrics, grouping, and filters.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ErrorResponse | ProcessMiningAggregateResponse]
    """

    kwargs = _get_kwargs(
        appian_id=appian_id,
        body=body,
        x_appian_api_version=x_appian_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    appian_id: str,
    *,
    client: AuthenticatedClient,
    body: ProcessMiningAggregateRequest,
    x_appian_api_version: str,
) -> Any | ErrorResponse | ProcessMiningAggregateResponse | None:
    """Query aggregated process mining data

     Execute one or more aggregation queries against the process mining event log
    for this business process. Returns metrics such as case counts, duration
    statistics, and activity frequencies.

    If the compute engine is not yet warm, returns 503 with
    a Retry-After header — the caller should re-submit the same request after
    the indicated interval.

    Args:
        appian_id (str):
        x_appian_api_version (str):  Example: 2026-01-08.
        body (ProcessMiningAggregateRequest): Contains one or more aggregation queries, each with
            scope, metrics, grouping, and filters.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ErrorResponse | ProcessMiningAggregateResponse
    """

    return (
        await asyncio_detailed(
            appian_id=appian_id,
            client=client,
            body=body,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
