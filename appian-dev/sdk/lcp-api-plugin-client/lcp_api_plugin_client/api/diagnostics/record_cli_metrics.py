from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.cli_metrics_result import CLIMetricsResult
from ...models.error import Error
from ...models.record_cli_metrics_request import RecordCLIMetricsRequest
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: RecordCLIMetricsRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_appian_api_version, Unset):
        headers["X-Appian-Api-Version"] = x_appian_api_version

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/metrics",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> CLIMetricsResult | Error | None:
    if response.status_code == 200:
        response_200 = CLIMetricsResult.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())

        return response_403

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[CLIMetricsResult | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: RecordCLIMetricsRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[CLIMetricsResult | Error]:
    """Record CLI usage metrics

     Records a batch of usage metrics from the appian-dev and SAIL CLIs in the site's product metrics.
    Neither CLI can reach the product-metrics collector itself, so this route is the only way their
    numbers arrive. Not intended for MCP tools or other callers.

    Each record is one value, in milliseconds, for one key. A key must begin with ``cli.`` and is stored
    as ``devmcp.cli.…``, so this route cannot write into the plugin's own key namespaces. Every value is
    recorded as its own observation, never folded into a count, so the key's mean, minimum and maximum
    survive.

    A malformed record is counted in ``rejected`` and skipped rather than failing the batch, and a batch
    over 20,000 records has its first 20,000 recorded and the rest counted as rejected. So a 200 means
    the batch was read, not that every record in it was accepted.

    Like every other POST, this route is refused with a 405 by the read-only plugin.

    **Implementation**: Backed by CliMetricsHandler.recordCliMetrics()

    Args:
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (RecordCLIMetricsRequest): A batch of CLI usage metrics, one record per observed
            value

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CLIMetricsResult | Error]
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
    client: AuthenticatedClient | Client,
    body: RecordCLIMetricsRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> CLIMetricsResult | Error | None:
    """Record CLI usage metrics

     Records a batch of usage metrics from the appian-dev and SAIL CLIs in the site's product metrics.
    Neither CLI can reach the product-metrics collector itself, so this route is the only way their
    numbers arrive. Not intended for MCP tools or other callers.

    Each record is one value, in milliseconds, for one key. A key must begin with ``cli.`` and is stored
    as ``devmcp.cli.…``, so this route cannot write into the plugin's own key namespaces. Every value is
    recorded as its own observation, never folded into a count, so the key's mean, minimum and maximum
    survive.

    A malformed record is counted in ``rejected`` and skipped rather than failing the batch, and a batch
    over 20,000 records has its first 20,000 recorded and the rest counted as rejected. So a 200 means
    the batch was read, not that every record in it was accepted.

    Like every other POST, this route is refused with a 405 by the read-only plugin.

    **Implementation**: Backed by CliMetricsHandler.recordCliMetrics()

    Args:
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (RecordCLIMetricsRequest): A batch of CLI usage metrics, one record per observed
            value

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CLIMetricsResult | Error
    """

    return sync_detailed(
        client=client,
        body=body,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: RecordCLIMetricsRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[CLIMetricsResult | Error]:
    """Record CLI usage metrics

     Records a batch of usage metrics from the appian-dev and SAIL CLIs in the site's product metrics.
    Neither CLI can reach the product-metrics collector itself, so this route is the only way their
    numbers arrive. Not intended for MCP tools or other callers.

    Each record is one value, in milliseconds, for one key. A key must begin with ``cli.`` and is stored
    as ``devmcp.cli.…``, so this route cannot write into the plugin's own key namespaces. Every value is
    recorded as its own observation, never folded into a count, so the key's mean, minimum and maximum
    survive.

    A malformed record is counted in ``rejected`` and skipped rather than failing the batch, and a batch
    over 20,000 records has its first 20,000 recorded and the rest counted as rejected. So a 200 means
    the batch was read, not that every record in it was accepted.

    Like every other POST, this route is refused with a 405 by the read-only plugin.

    **Implementation**: Backed by CliMetricsHandler.recordCliMetrics()

    Args:
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (RecordCLIMetricsRequest): A batch of CLI usage metrics, one record per observed
            value

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CLIMetricsResult | Error]
    """

    kwargs = _get_kwargs(
        body=body,
        x_appian_api_version=x_appian_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: RecordCLIMetricsRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> CLIMetricsResult | Error | None:
    """Record CLI usage metrics

     Records a batch of usage metrics from the appian-dev and SAIL CLIs in the site's product metrics.
    Neither CLI can reach the product-metrics collector itself, so this route is the only way their
    numbers arrive. Not intended for MCP tools or other callers.

    Each record is one value, in milliseconds, for one key. A key must begin with ``cli.`` and is stored
    as ``devmcp.cli.…``, so this route cannot write into the plugin's own key namespaces. Every value is
    recorded as its own observation, never folded into a count, so the key's mean, minimum and maximum
    survive.

    A malformed record is counted in ``rejected`` and skipped rather than failing the batch, and a batch
    over 20,000 records has its first 20,000 recorded and the rest counted as rejected. So a 200 means
    the batch was read, not that every record in it was accepted.

    Like every other POST, this route is refused with a 405 by the read-only plugin.

    **Implementation**: Backed by CliMetricsHandler.recordCliMetrics()

    Args:
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (RecordCLIMetricsRequest): A batch of CLI usage metrics, one record per observed
            value

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CLIMetricsResult | Error
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
