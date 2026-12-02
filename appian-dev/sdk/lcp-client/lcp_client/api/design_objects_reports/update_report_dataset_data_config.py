from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.report_dataset_data_config import ReportDatasetDataConfig
from ...types import Response


def _get_kwargs(
    appian_id: str,
    *,
    body: ReportDatasetDataConfig,
    x_appian_api_version: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["X-Appian-Api-Version"] = x_appian_api_version

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/design-objects/reports/{appian_id}/dataset/data-config".format(
            appian_id=quote(str(appian_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | ReportDatasetDataConfig | None:
    if response.status_code == 200:
        response_200 = ReportDatasetDataConfig.from_dict(response.json())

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
) -> Response[ErrorResponse | ReportDatasetDataConfig]:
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
    body: ReportDatasetDataConfig,
    x_appian_api_version: str,
) -> Response[ErrorResponse | ReportDatasetDataConfig]:
    """Replace report data configuration

     Full replacement of the report's data query configuration: filters, sorts,
    links, user filters, actions, drilldown target, and field renames. All fields
    in the request body replace the existing configuration.
    Only valid for reports with reportType=DATASET.

    Args:
        appian_id (str):
        x_appian_api_version (str):  Example: 2026-01-08.
        body (ReportDatasetDataConfig):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | ReportDatasetDataConfig]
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
    body: ReportDatasetDataConfig,
    x_appian_api_version: str,
) -> ErrorResponse | ReportDatasetDataConfig | None:
    """Replace report data configuration

     Full replacement of the report's data query configuration: filters, sorts,
    links, user filters, actions, drilldown target, and field renames. All fields
    in the request body replace the existing configuration.
    Only valid for reports with reportType=DATASET.

    Args:
        appian_id (str):
        x_appian_api_version (str):  Example: 2026-01-08.
        body (ReportDatasetDataConfig):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | ReportDatasetDataConfig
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
    body: ReportDatasetDataConfig,
    x_appian_api_version: str,
) -> Response[ErrorResponse | ReportDatasetDataConfig]:
    """Replace report data configuration

     Full replacement of the report's data query configuration: filters, sorts,
    links, user filters, actions, drilldown target, and field renames. All fields
    in the request body replace the existing configuration.
    Only valid for reports with reportType=DATASET.

    Args:
        appian_id (str):
        x_appian_api_version (str):  Example: 2026-01-08.
        body (ReportDatasetDataConfig):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | ReportDatasetDataConfig]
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
    body: ReportDatasetDataConfig,
    x_appian_api_version: str,
) -> ErrorResponse | ReportDatasetDataConfig | None:
    """Replace report data configuration

     Full replacement of the report's data query configuration: filters, sorts,
    links, user filters, actions, drilldown target, and field renames. All fields
    in the request body replace the existing configuration.
    Only valid for reports with reportType=DATASET.

    Args:
        appian_id (str):
        x_appian_api_version (str):  Example: 2026-01-08.
        body (ReportDatasetDataConfig):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | ReportDatasetDataConfig
    """

    return (
        await asyncio_detailed(
            appian_id=appian_id,
            client=client,
            body=body,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
