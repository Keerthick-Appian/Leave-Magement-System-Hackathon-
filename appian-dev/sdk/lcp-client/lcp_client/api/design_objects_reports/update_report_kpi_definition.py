from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.count_kpi_definition import CountKPIDefinition
from ...models.duration_kpi_definition import DurationKPIDefinition
from ...models.error_response import ErrorResponse
from ...types import Response


def _get_kwargs(
    appian_id: str,
    *,
    body: CountKPIDefinition | DurationKPIDefinition,
    x_appian_api_version: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["X-Appian-Api-Version"] = x_appian_api_version

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/design-objects/reports/{appian_id}/kpi-definition".format(
            appian_id=quote(str(appian_id), safe=""),
        ),
    }

    if isinstance(body, CountKPIDefinition):
        _kwargs["json"] = body.to_dict()
    else:
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> CountKPIDefinition | DurationKPIDefinition | ErrorResponse | None:
    if response.status_code == 200:

        def _parse_response_200(data: object) -> CountKPIDefinition | DurationKPIDefinition:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_report_process_kpi_definition_type_0 = CountKPIDefinition.from_dict(data)

                return componentsschemas_report_process_kpi_definition_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            componentsschemas_report_process_kpi_definition_type_1 = DurationKPIDefinition.from_dict(data)

            return componentsschemas_report_process_kpi_definition_type_1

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
) -> Response[CountKPIDefinition | DurationKPIDefinition | ErrorResponse]:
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
    body: CountKPIDefinition | DurationKPIDefinition,
    x_appian_api_version: str,
) -> Response[CountKPIDefinition | DurationKPIDefinition | ErrorResponse]:
    """Replace KPI definition

     Full replacement of the KPI definition on a Process KPI Report. Only valid for reports with
    reportType=PROCESS_KPI. The request body is a discriminated union keyed on kpiType. The
    kpiType of the definition cannot be changed — the request must use the same kpiType as the
    existing report. Attempts to change kpiType will be rejected with 400.
    Requires Business Process Viewer access to the report's Business Process.

    Args:
        appian_id (str):
        x_appian_api_version (str):  Example: 2026-01-08.
        body (CountKPIDefinition | DurationKPIDefinition): The KPI definition for a Process KPI
            Report. This is a discriminated union — the `kpiType` field determines which measurement
            type applies.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CountKPIDefinition | DurationKPIDefinition | ErrorResponse]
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
    body: CountKPIDefinition | DurationKPIDefinition,
    x_appian_api_version: str,
) -> CountKPIDefinition | DurationKPIDefinition | ErrorResponse | None:
    """Replace KPI definition

     Full replacement of the KPI definition on a Process KPI Report. Only valid for reports with
    reportType=PROCESS_KPI. The request body is a discriminated union keyed on kpiType. The
    kpiType of the definition cannot be changed — the request must use the same kpiType as the
    existing report. Attempts to change kpiType will be rejected with 400.
    Requires Business Process Viewer access to the report's Business Process.

    Args:
        appian_id (str):
        x_appian_api_version (str):  Example: 2026-01-08.
        body (CountKPIDefinition | DurationKPIDefinition): The KPI definition for a Process KPI
            Report. This is a discriminated union — the `kpiType` field determines which measurement
            type applies.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CountKPIDefinition | DurationKPIDefinition | ErrorResponse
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
    body: CountKPIDefinition | DurationKPIDefinition,
    x_appian_api_version: str,
) -> Response[CountKPIDefinition | DurationKPIDefinition | ErrorResponse]:
    """Replace KPI definition

     Full replacement of the KPI definition on a Process KPI Report. Only valid for reports with
    reportType=PROCESS_KPI. The request body is a discriminated union keyed on kpiType. The
    kpiType of the definition cannot be changed — the request must use the same kpiType as the
    existing report. Attempts to change kpiType will be rejected with 400.
    Requires Business Process Viewer access to the report's Business Process.

    Args:
        appian_id (str):
        x_appian_api_version (str):  Example: 2026-01-08.
        body (CountKPIDefinition | DurationKPIDefinition): The KPI definition for a Process KPI
            Report. This is a discriminated union — the `kpiType` field determines which measurement
            type applies.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CountKPIDefinition | DurationKPIDefinition | ErrorResponse]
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
    body: CountKPIDefinition | DurationKPIDefinition,
    x_appian_api_version: str,
) -> CountKPIDefinition | DurationKPIDefinition | ErrorResponse | None:
    """Replace KPI definition

     Full replacement of the KPI definition on a Process KPI Report. Only valid for reports with
    reportType=PROCESS_KPI. The request body is a discriminated union keyed on kpiType. The
    kpiType of the definition cannot be changed — the request must use the same kpiType as the
    existing report. Attempts to change kpiType will be rejected with 400.
    Requires Business Process Viewer access to the report's Business Process.

    Args:
        appian_id (str):
        x_appian_api_version (str):  Example: 2026-01-08.
        body (CountKPIDefinition | DurationKPIDefinition): The KPI definition for a Process KPI
            Report. This is a discriminated union — the `kpiType` field determines which measurement
            type applies.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CountKPIDefinition | DurationKPIDefinition | ErrorResponse
    """

    return (
        await asyncio_detailed(
            appian_id=appian_id,
            client=client,
            body=body,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
