from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.dataset_report import DatasetReport
from ...models.error_response import ErrorResponse
from ...models.process_kpi_report import ProcessKPIReport
from ...models.process_report import ProcessReport
from ...models.update_report_request import UpdateReportRequest
from ...types import Response


def _get_kwargs(
    appian_id: str,
    *,
    body: UpdateReportRequest,
    x_appian_api_version: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["X-Appian-Api-Version"] = x_appian_api_version

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/design-objects/reports/{appian_id}".format(
            appian_id=quote(str(appian_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> DatasetReport | ProcessKPIReport | ProcessReport | ErrorResponse | None:
    if response.status_code == 200:

        def _parse_response_200(data: object) -> DatasetReport | ProcessKPIReport | ProcessReport:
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

        response_200 = _parse_response_200(response.json())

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
) -> Response[DatasetReport | ProcessKPIReport | ProcessReport | ErrorResponse]:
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
    body: UpdateReportRequest,
    x_appian_api_version: str,
) -> Response[DatasetReport | ProcessKPIReport | ProcessReport | ErrorResponse]:
    """Update report core properties

     Update a report's name and/or description.

    Args:
        appian_id (str):
        x_appian_api_version (str):  Example: 2026-01-08.
        body (UpdateReportRequest): Schema for updating a report's core properties. Only name and
            description can be changed via the root endpoint. Use sub-resource endpoints for updating
            things like columns, data config, visualization, KPi definition, etc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DatasetReport | ProcessKPIReport | ProcessReport | ErrorResponse]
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
    body: UpdateReportRequest,
    x_appian_api_version: str,
) -> DatasetReport | ProcessKPIReport | ProcessReport | ErrorResponse | None:
    """Update report core properties

     Update a report's name and/or description.

    Args:
        appian_id (str):
        x_appian_api_version (str):  Example: 2026-01-08.
        body (UpdateReportRequest): Schema for updating a report's core properties. Only name and
            description can be changed via the root endpoint. Use sub-resource endpoints for updating
            things like columns, data config, visualization, KPi definition, etc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DatasetReport | ProcessKPIReport | ProcessReport | ErrorResponse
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
    body: UpdateReportRequest,
    x_appian_api_version: str,
) -> Response[DatasetReport | ProcessKPIReport | ProcessReport | ErrorResponse]:
    """Update report core properties

     Update a report's name and/or description.

    Args:
        appian_id (str):
        x_appian_api_version (str):  Example: 2026-01-08.
        body (UpdateReportRequest): Schema for updating a report's core properties. Only name and
            description can be changed via the root endpoint. Use sub-resource endpoints for updating
            things like columns, data config, visualization, KPi definition, etc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DatasetReport | ProcessKPIReport | ProcessReport | ErrorResponse]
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
    body: UpdateReportRequest,
    x_appian_api_version: str,
) -> DatasetReport | ProcessKPIReport | ProcessReport | ErrorResponse | None:
    """Update report core properties

     Update a report's name and/or description.

    Args:
        appian_id (str):
        x_appian_api_version (str):  Example: 2026-01-08.
        body (UpdateReportRequest): Schema for updating a report's core properties. Only name and
            description can be changed via the root endpoint. Use sub-resource endpoints for updating
            things like columns, data config, visualization, KPi definition, etc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DatasetReport | ProcessKPIReport | ProcessReport | ErrorResponse
    """

    return (
        await asyncio_detailed(
            appian_id=appian_id,
            client=client,
            body=body,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
