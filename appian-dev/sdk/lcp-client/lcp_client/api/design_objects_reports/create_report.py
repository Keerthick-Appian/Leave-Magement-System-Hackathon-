from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.create_dataset_report_request import CreateDatasetReportRequest
from ...models.create_process_kpi_report_request import CreateProcessKPIReportRequest
from ...models.create_process_report_request import CreateProcessReportRequest
from ...models.dataset_report import DatasetReport
from ...models.error_response import ErrorResponse
from ...models.process_kpi_report import ProcessKPIReport
from ...models.process_report import ProcessReport
from ...types import Response


def _get_kwargs(
    *,
    body: CreateDatasetReportRequest | CreateProcessKPIReportRequest | CreateProcessReportRequest,
    x_appian_api_version: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["X-Appian-Api-Version"] = x_appian_api_version

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/design-objects/reports",
    }

    if isinstance(body, CreateDatasetReportRequest):
        _kwargs["json"] = body.to_dict()
    elif isinstance(body, CreateProcessKPIReportRequest):
        _kwargs["json"] = body.to_dict()
    else:
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> DatasetReport | ProcessKPIReport | ProcessReport | ErrorResponse | None:
    if response.status_code == 201:

        def _parse_response_201(data: object) -> DatasetReport | ProcessKPIReport | ProcessReport:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_report_type_0 = DatasetReport.from_dict(data)

                return componentsschemas_report_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_report_type_1 = ProcessKPIReport.from_dict(data)

                return componentsschemas_report_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            componentsschemas_report_type_2 = ProcessReport.from_dict(data)

            return componentsschemas_report_type_2

        response_201 = _parse_response_201(response.json())

        return response_201

    if response.status_code == 400:
        response_400 = ErrorResponse.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = ErrorResponse.from_dict(response.json())

        return response_401

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[DatasetReport | ProcessKPIReport | ProcessReport | ErrorResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: CreateDatasetReportRequest | CreateProcessKPIReportRequest | CreateProcessReportRequest,
    x_appian_api_version: str,
) -> Response[DatasetReport | ProcessKPIReport | ProcessReport | ErrorResponse]:
    """Create a new report

     Create a report with core properties and optional initial column selection.
    The response includes the full Report object (without expanded sub-resources).
    For PROCESS_KPI reports, the caller must have Business Process Viewer access to the referenced
    Business Process.

    Args:
        x_appian_api_version (str):  Example: 2026-01-08.
        body (CreateDatasetReportRequest | CreateProcessKPIReportRequest |
            CreateProcessReportRequest): Request body for creating a new report. This is a
            discriminated union — the `reportType` field determines which creation schema applies.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DatasetReport | ProcessKPIReport | ProcessReport | ErrorResponse]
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
    body: CreateDatasetReportRequest | CreateProcessKPIReportRequest | CreateProcessReportRequest,
    x_appian_api_version: str,
) -> DatasetReport | ProcessKPIReport | ProcessReport | ErrorResponse | None:
    """Create a new report

     Create a report with core properties and optional initial column selection.
    The response includes the full Report object (without expanded sub-resources).
    For PROCESS_KPI reports, the caller must have Business Process Viewer access to the referenced
    Business Process.

    Args:
        x_appian_api_version (str):  Example: 2026-01-08.
        body (CreateDatasetReportRequest | CreateProcessKPIReportRequest |
            CreateProcessReportRequest): Request body for creating a new report. This is a
            discriminated union — the `reportType` field determines which creation schema applies.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DatasetReport | ProcessKPIReport | ProcessReport | ErrorResponse
    """

    return sync_detailed(
        client=client,
        body=body,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: CreateDatasetReportRequest | CreateProcessKPIReportRequest | CreateProcessReportRequest,
    x_appian_api_version: str,
) -> Response[DatasetReport | ProcessKPIReport | ProcessReport | ErrorResponse]:
    """Create a new report

     Create a report with core properties and optional initial column selection.
    The response includes the full Report object (without expanded sub-resources).
    For PROCESS_KPI reports, the caller must have Business Process Viewer access to the referenced
    Business Process.

    Args:
        x_appian_api_version (str):  Example: 2026-01-08.
        body (CreateDatasetReportRequest | CreateProcessKPIReportRequest |
            CreateProcessReportRequest): Request body for creating a new report. This is a
            discriminated union — the `reportType` field determines which creation schema applies.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DatasetReport | ProcessKPIReport | ProcessReport | ErrorResponse]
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
    body: CreateDatasetReportRequest | CreateProcessKPIReportRequest | CreateProcessReportRequest,
    x_appian_api_version: str,
) -> DatasetReport | ProcessKPIReport | ProcessReport | ErrorResponse | None:
    """Create a new report

     Create a report with core properties and optional initial column selection.
    The response includes the full Report object (without expanded sub-resources).
    For PROCESS_KPI reports, the caller must have Business Process Viewer access to the referenced
    Business Process.

    Args:
        x_appian_api_version (str):  Example: 2026-01-08.
        body (CreateDatasetReportRequest | CreateProcessKPIReportRequest |
            CreateProcessReportRequest): Request body for creating a new report. This is a
            discriminated union — the `reportType` field determines which creation schema applies.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DatasetReport | ProcessKPIReport | ProcessReport | ErrorResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
