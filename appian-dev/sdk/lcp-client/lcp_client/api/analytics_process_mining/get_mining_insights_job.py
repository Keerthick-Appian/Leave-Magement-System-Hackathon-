from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.process_mining_insights_job import ProcessMiningInsightsJob
from ...types import Response


def _get_kwargs(
    appian_id: str,
    job_id: UUID,
    *,
    x_appian_api_version: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["X-Appian-Api-Version"] = x_appian_api_version

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/analytics/business-processes/{appian_id}/insights-jobs/{job_id}".format(
            appian_id=quote(str(appian_id), safe=""),
            job_id=quote(str(job_id), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | ProcessMiningInsightsJob | None:
    if response.status_code == 200:
        response_200 = ProcessMiningInsightsJob.from_dict(response.json())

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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ErrorResponse | ProcessMiningInsightsJob]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    appian_id: str,
    job_id: UUID,
    *,
    client: AuthenticatedClient,
    x_appian_api_version: str,
) -> Response[ErrorResponse | ProcessMiningInsightsJob]:
    """Get insight generation job status and results

     Poll the status of an insight generation job. When complete, the response
    includes the generated insights with statistically ranked multi-factor
    explanations.

    Args:
        appian_id (str):
        job_id (UUID):
        x_appian_api_version (str):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | ProcessMiningInsightsJob]
    """

    kwargs = _get_kwargs(
        appian_id=appian_id,
        job_id=job_id,
        x_appian_api_version=x_appian_api_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    appian_id: str,
    job_id: UUID,
    *,
    client: AuthenticatedClient,
    x_appian_api_version: str,
) -> ErrorResponse | ProcessMiningInsightsJob | None:
    """Get insight generation job status and results

     Poll the status of an insight generation job. When complete, the response
    includes the generated insights with statistically ranked multi-factor
    explanations.

    Args:
        appian_id (str):
        job_id (UUID):
        x_appian_api_version (str):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | ProcessMiningInsightsJob
    """

    return sync_detailed(
        appian_id=appian_id,
        job_id=job_id,
        client=client,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    appian_id: str,
    job_id: UUID,
    *,
    client: AuthenticatedClient,
    x_appian_api_version: str,
) -> Response[ErrorResponse | ProcessMiningInsightsJob]:
    """Get insight generation job status and results

     Poll the status of an insight generation job. When complete, the response
    includes the generated insights with statistically ranked multi-factor
    explanations.

    Args:
        appian_id (str):
        job_id (UUID):
        x_appian_api_version (str):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | ProcessMiningInsightsJob]
    """

    kwargs = _get_kwargs(
        appian_id=appian_id,
        job_id=job_id,
        x_appian_api_version=x_appian_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    appian_id: str,
    job_id: UUID,
    *,
    client: AuthenticatedClient,
    x_appian_api_version: str,
) -> ErrorResponse | ProcessMiningInsightsJob | None:
    """Get insight generation job status and results

     Poll the status of an insight generation job. When complete, the response
    includes the generated insights with statistically ranked multi-factor
    explanations.

    Args:
        appian_id (str):
        job_id (UUID):
        x_appian_api_version (str):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | ProcessMiningInsightsJob
    """

    return (
        await asyncio_detailed(
            appian_id=appian_id,
            job_id=job_id,
            client=client,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
