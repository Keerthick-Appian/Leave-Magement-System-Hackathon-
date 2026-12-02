from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.report_area_visualization import ReportAreaVisualization
from ...models.report_bar_visualization import ReportBarVisualization
from ...models.report_column_visualization import ReportColumnVisualization
from ...models.report_grid_visualization import ReportGridVisualization
from ...models.report_heatmap_visualization import ReportHeatmapVisualization
from ...models.report_kpi_visualization import ReportKpiVisualization
from ...models.report_line_visualization import ReportLineVisualization
from ...models.report_pie_visualization import ReportPieVisualization
from ...models.report_process_diagram_visualization import ReportProcessDiagramVisualization
from ...models.report_scatter_visualization import ReportScatterVisualization
from ...types import Response


def _get_kwargs(
    appian_id: str,
    *,
    body: ReportAreaVisualization
    | ReportBarVisualization
    | ReportColumnVisualization
    | ReportGridVisualization
    | ReportHeatmapVisualization
    | ReportKpiVisualization
    | ReportLineVisualization
    | ReportPieVisualization
    | ReportProcessDiagramVisualization
    | ReportScatterVisualization,
    x_appian_api_version: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["X-Appian-Api-Version"] = x_appian_api_version

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/design-objects/reports/{appian_id}/visualization".format(
            appian_id=quote(str(appian_id), safe=""),
        ),
    }

    if isinstance(body, ReportGridVisualization):
        _kwargs["json"] = body.to_dict()
    elif isinstance(body, ReportPieVisualization):
        _kwargs["json"] = body.to_dict()
    elif isinstance(body, ReportLineVisualization):
        _kwargs["json"] = body.to_dict()
    elif isinstance(body, ReportColumnVisualization):
        _kwargs["json"] = body.to_dict()
    elif isinstance(body, ReportBarVisualization):
        _kwargs["json"] = body.to_dict()
    elif isinstance(body, ReportAreaVisualization):
        _kwargs["json"] = body.to_dict()
    elif isinstance(body, ReportScatterVisualization):
        _kwargs["json"] = body.to_dict()
    elif isinstance(body, ReportKpiVisualization):
        _kwargs["json"] = body.to_dict()
    elif isinstance(body, ReportHeatmapVisualization):
        _kwargs["json"] = body.to_dict()
    else:
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> (
    ErrorResponse
    | ReportAreaVisualization
    | ReportBarVisualization
    | ReportColumnVisualization
    | ReportGridVisualization
    | ReportHeatmapVisualization
    | ReportKpiVisualization
    | ReportLineVisualization
    | ReportPieVisualization
    | ReportProcessDiagramVisualization
    | ReportScatterVisualization
    | None
):
    if response.status_code == 200:

        def _parse_response_200(
            data: object,
        ) -> (
            ReportAreaVisualization
            | ReportBarVisualization
            | ReportColumnVisualization
            | ReportGridVisualization
            | ReportHeatmapVisualization
            | ReportKpiVisualization
            | ReportLineVisualization
            | ReportPieVisualization
            | ReportProcessDiagramVisualization
            | ReportScatterVisualization
        ):
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_report_visualization_type_0 = ReportGridVisualization.from_dict(data)

                return componentsschemas_report_visualization_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_report_visualization_type_1 = ReportPieVisualization.from_dict(data)

                return componentsschemas_report_visualization_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_report_visualization_type_2 = ReportLineVisualization.from_dict(data)

                return componentsschemas_report_visualization_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_report_visualization_type_3 = ReportColumnVisualization.from_dict(data)

                return componentsschemas_report_visualization_type_3
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_report_visualization_type_4 = ReportBarVisualization.from_dict(data)

                return componentsschemas_report_visualization_type_4
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_report_visualization_type_5 = ReportAreaVisualization.from_dict(data)

                return componentsschemas_report_visualization_type_5
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_report_visualization_type_6 = ReportScatterVisualization.from_dict(data)

                return componentsschemas_report_visualization_type_6
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_report_visualization_type_7 = ReportKpiVisualization.from_dict(data)

                return componentsschemas_report_visualization_type_7
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_report_visualization_type_8 = ReportHeatmapVisualization.from_dict(data)

                return componentsschemas_report_visualization_type_8
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            componentsschemas_report_visualization_type_9 = ReportProcessDiagramVisualization.from_dict(data)

            return componentsschemas_report_visualization_type_9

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
) -> Response[
    ErrorResponse
    | ReportAreaVisualization
    | ReportBarVisualization
    | ReportColumnVisualization
    | ReportGridVisualization
    | ReportHeatmapVisualization
    | ReportKpiVisualization
    | ReportLineVisualization
    | ReportPieVisualization
    | ReportProcessDiagramVisualization
    | ReportScatterVisualization
]:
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
    body: ReportAreaVisualization
    | ReportBarVisualization
    | ReportColumnVisualization
    | ReportGridVisualization
    | ReportHeatmapVisualization
    | ReportKpiVisualization
    | ReportLineVisualization
    | ReportPieVisualization
    | ReportProcessDiagramVisualization
    | ReportScatterVisualization,
    x_appian_api_version: str,
) -> Response[
    ErrorResponse
    | ReportAreaVisualization
    | ReportBarVisualization
    | ReportColumnVisualization
    | ReportGridVisualization
    | ReportHeatmapVisualization
    | ReportKpiVisualization
    | ReportLineVisualization
    | ReportPieVisualization
    | ReportProcessDiagramVisualization
    | ReportScatterVisualization
]:
    """Replace report visualization

     Full replacement of the report's visualization configuration. The request
    body is a discriminated union keyed on the type field — each visualization
    type has its own schema containing only the valid display options.
    Only valid for reports with reportType=DATASET or PROCESS.

    Args:
        appian_id (str):
        x_appian_api_version (str):  Example: 2026-01-08.
        body (ReportAreaVisualization | ReportBarVisualization | ReportColumnVisualization |
            ReportGridVisualization | ReportHeatmapVisualization | ReportKpiVisualization |
            ReportLineVisualization | ReportPieVisualization | ReportProcessDiagramVisualization |
            ReportScatterVisualization): Visualization configuration for a Dataset or Process Report.
            This is a thin oneOf parent with only the discriminator property — see ADR-APAPI-0002
            (Option 5). ReportChartDisplayBase and ReportStandardChartBase exist solely for
            conformance testing. Each concrete visualization type is flat and redeclares all inherited
            properties.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | ReportAreaVisualization | ReportBarVisualization | ReportColumnVisualization | ReportGridVisualization | ReportHeatmapVisualization | ReportKpiVisualization | ReportLineVisualization | ReportPieVisualization | ReportProcessDiagramVisualization | ReportScatterVisualization]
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
    body: ReportAreaVisualization
    | ReportBarVisualization
    | ReportColumnVisualization
    | ReportGridVisualization
    | ReportHeatmapVisualization
    | ReportKpiVisualization
    | ReportLineVisualization
    | ReportPieVisualization
    | ReportProcessDiagramVisualization
    | ReportScatterVisualization,
    x_appian_api_version: str,
) -> (
    ErrorResponse
    | ReportAreaVisualization
    | ReportBarVisualization
    | ReportColumnVisualization
    | ReportGridVisualization
    | ReportHeatmapVisualization
    | ReportKpiVisualization
    | ReportLineVisualization
    | ReportPieVisualization
    | ReportProcessDiagramVisualization
    | ReportScatterVisualization
    | None
):
    """Replace report visualization

     Full replacement of the report's visualization configuration. The request
    body is a discriminated union keyed on the type field — each visualization
    type has its own schema containing only the valid display options.
    Only valid for reports with reportType=DATASET or PROCESS.

    Args:
        appian_id (str):
        x_appian_api_version (str):  Example: 2026-01-08.
        body (ReportAreaVisualization | ReportBarVisualization | ReportColumnVisualization |
            ReportGridVisualization | ReportHeatmapVisualization | ReportKpiVisualization |
            ReportLineVisualization | ReportPieVisualization | ReportProcessDiagramVisualization |
            ReportScatterVisualization): Visualization configuration for a Dataset or Process Report.
            This is a thin oneOf parent with only the discriminator property — see ADR-APAPI-0002
            (Option 5). ReportChartDisplayBase and ReportStandardChartBase exist solely for
            conformance testing. Each concrete visualization type is flat and redeclares all inherited
            properties.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | ReportAreaVisualization | ReportBarVisualization | ReportColumnVisualization | ReportGridVisualization | ReportHeatmapVisualization | ReportKpiVisualization | ReportLineVisualization | ReportPieVisualization | ReportProcessDiagramVisualization | ReportScatterVisualization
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
    body: ReportAreaVisualization
    | ReportBarVisualization
    | ReportColumnVisualization
    | ReportGridVisualization
    | ReportHeatmapVisualization
    | ReportKpiVisualization
    | ReportLineVisualization
    | ReportPieVisualization
    | ReportProcessDiagramVisualization
    | ReportScatterVisualization,
    x_appian_api_version: str,
) -> Response[
    ErrorResponse
    | ReportAreaVisualization
    | ReportBarVisualization
    | ReportColumnVisualization
    | ReportGridVisualization
    | ReportHeatmapVisualization
    | ReportKpiVisualization
    | ReportLineVisualization
    | ReportPieVisualization
    | ReportProcessDiagramVisualization
    | ReportScatterVisualization
]:
    """Replace report visualization

     Full replacement of the report's visualization configuration. The request
    body is a discriminated union keyed on the type field — each visualization
    type has its own schema containing only the valid display options.
    Only valid for reports with reportType=DATASET or PROCESS.

    Args:
        appian_id (str):
        x_appian_api_version (str):  Example: 2026-01-08.
        body (ReportAreaVisualization | ReportBarVisualization | ReportColumnVisualization |
            ReportGridVisualization | ReportHeatmapVisualization | ReportKpiVisualization |
            ReportLineVisualization | ReportPieVisualization | ReportProcessDiagramVisualization |
            ReportScatterVisualization): Visualization configuration for a Dataset or Process Report.
            This is a thin oneOf parent with only the discriminator property — see ADR-APAPI-0002
            (Option 5). ReportChartDisplayBase and ReportStandardChartBase exist solely for
            conformance testing. Each concrete visualization type is flat and redeclares all inherited
            properties.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | ReportAreaVisualization | ReportBarVisualization | ReportColumnVisualization | ReportGridVisualization | ReportHeatmapVisualization | ReportKpiVisualization | ReportLineVisualization | ReportPieVisualization | ReportProcessDiagramVisualization | ReportScatterVisualization]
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
    body: ReportAreaVisualization
    | ReportBarVisualization
    | ReportColumnVisualization
    | ReportGridVisualization
    | ReportHeatmapVisualization
    | ReportKpiVisualization
    | ReportLineVisualization
    | ReportPieVisualization
    | ReportProcessDiagramVisualization
    | ReportScatterVisualization,
    x_appian_api_version: str,
) -> (
    ErrorResponse
    | ReportAreaVisualization
    | ReportBarVisualization
    | ReportColumnVisualization
    | ReportGridVisualization
    | ReportHeatmapVisualization
    | ReportKpiVisualization
    | ReportLineVisualization
    | ReportPieVisualization
    | ReportProcessDiagramVisualization
    | ReportScatterVisualization
    | None
):
    """Replace report visualization

     Full replacement of the report's visualization configuration. The request
    body is a discriminated union keyed on the type field — each visualization
    type has its own schema containing only the valid display options.
    Only valid for reports with reportType=DATASET or PROCESS.

    Args:
        appian_id (str):
        x_appian_api_version (str):  Example: 2026-01-08.
        body (ReportAreaVisualization | ReportBarVisualization | ReportColumnVisualization |
            ReportGridVisualization | ReportHeatmapVisualization | ReportKpiVisualization |
            ReportLineVisualization | ReportPieVisualization | ReportProcessDiagramVisualization |
            ReportScatterVisualization): Visualization configuration for a Dataset or Process Report.
            This is a thin oneOf parent with only the discriminator property — see ADR-APAPI-0002
            (Option 5). ReportChartDisplayBase and ReportStandardChartBase exist solely for
            conformance testing. Each concrete visualization type is flat and redeclares all inherited
            properties.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | ReportAreaVisualization | ReportBarVisualization | ReportColumnVisualization | ReportGridVisualization | ReportHeatmapVisualization | ReportKpiVisualization | ReportLineVisualization | ReportPieVisualization | ReportProcessDiagramVisualization | ReportScatterVisualization
    """

    return (
        await asyncio_detailed(
            appian_id=appian_id,
            client=client,
            body=body,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
