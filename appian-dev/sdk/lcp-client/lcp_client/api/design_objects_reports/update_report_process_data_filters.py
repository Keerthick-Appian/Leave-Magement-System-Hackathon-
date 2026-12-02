from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.process_report_activity_duration_filter import ProcessReportActivityDurationFilter
from ...models.process_report_activity_filter import ProcessReportActivityFilter
from ...models.process_report_attribute_filter import ProcessReportAttributeFilter
from ...models.process_report_case_duration_filter import ProcessReportCaseDurationFilter
from ...models.process_report_sequence_duration_filter import ProcessReportSequenceDurationFilter
from ...models.process_report_sequence_filter import ProcessReportSequenceFilter
from ...types import Response


def _get_kwargs(
    appian_id: str,
    *,
    body: list[
        ProcessReportActivityDurationFilter
        | ProcessReportActivityFilter
        | ProcessReportAttributeFilter
        | ProcessReportCaseDurationFilter
        | ProcessReportSequenceDurationFilter
        | ProcessReportSequenceFilter
    ],
    x_appian_api_version: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["X-Appian-Api-Version"] = x_appian_api_version

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/design-objects/reports/{appian_id}/process-data-filters".format(
            appian_id=quote(str(appian_id), safe=""),
        ),
    }

    _kwargs["json"] = []
    for body_item_data in body:
        body_item: dict[str, Any]
        if isinstance(body_item_data, ProcessReportAttributeFilter):
            body_item = body_item_data.to_dict()
        elif isinstance(body_item_data, ProcessReportActivityFilter):
            body_item = body_item_data.to_dict()
        elif isinstance(body_item_data, ProcessReportSequenceFilter):
            body_item = body_item_data.to_dict()
        elif isinstance(body_item_data, ProcessReportCaseDurationFilter):
            body_item = body_item_data.to_dict()
        elif isinstance(body_item_data, ProcessReportActivityDurationFilter):
            body_item = body_item_data.to_dict()
        else:
            body_item = body_item_data.to_dict()

        _kwargs["json"].append(body_item)

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> (
    ErrorResponse
    | list[
        ProcessReportActivityDurationFilter
        | ProcessReportActivityFilter
        | ProcessReportAttributeFilter
        | ProcessReportCaseDurationFilter
        | ProcessReportSequenceDurationFilter
        | ProcessReportSequenceFilter
    ]
    | None
):
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:

            def _parse_response_200_item(
                data: object,
            ) -> (
                ProcessReportActivityDurationFilter
                | ProcessReportActivityFilter
                | ProcessReportAttributeFilter
                | ProcessReportCaseDurationFilter
                | ProcessReportSequenceDurationFilter
                | ProcessReportSequenceFilter
            ):
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    componentsschemas_report_process_filter_type_0 = ProcessReportAttributeFilter.from_dict(data)

                    return componentsschemas_report_process_filter_type_0
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    componentsschemas_report_process_filter_type_1 = ProcessReportActivityFilter.from_dict(data)

                    return componentsschemas_report_process_filter_type_1
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    componentsschemas_report_process_filter_type_2 = ProcessReportSequenceFilter.from_dict(data)

                    return componentsschemas_report_process_filter_type_2
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    componentsschemas_report_process_filter_type_3 = ProcessReportCaseDurationFilter.from_dict(data)

                    return componentsschemas_report_process_filter_type_3
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    componentsschemas_report_process_filter_type_4 = ProcessReportActivityDurationFilter.from_dict(data)

                    return componentsschemas_report_process_filter_type_4
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_report_process_filter_type_5 = ProcessReportSequenceDurationFilter.from_dict(data)

                return componentsschemas_report_process_filter_type_5

            response_200_item = _parse_response_200_item(response_200_item_data)

            response_200.append(response_200_item)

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
    | list[
        ProcessReportActivityDurationFilter
        | ProcessReportActivityFilter
        | ProcessReportAttributeFilter
        | ProcessReportCaseDurationFilter
        | ProcessReportSequenceDurationFilter
        | ProcessReportSequenceFilter
    ]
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
    body: list[
        ProcessReportActivityDurationFilter
        | ProcessReportActivityFilter
        | ProcessReportAttributeFilter
        | ProcessReportCaseDurationFilter
        | ProcessReportSequenceDurationFilter
        | ProcessReportSequenceFilter
    ],
    x_appian_api_version: str,
) -> Response[
    ErrorResponse
    | list[
        ProcessReportActivityDurationFilter
        | ProcessReportActivityFilter
        | ProcessReportAttributeFilter
        | ProcessReportCaseDurationFilter
        | ProcessReportSequenceDurationFilter
        | ProcessReportSequenceFilter
    ]
]:
    """Replace the process data filters on a Report

     Full replacement of the process data filters on a Report.
    Only valid for reports with reportType=PROCESS_KPI.
    Requires Business Process Viewer access to the report's Business Process.

    Args:
        appian_id (str):
        x_appian_api_version (str):  Example: 2026-01-08.
        body (list[ProcessReportActivityDurationFilter | ProcessReportActivityFilter |
            ProcessReportAttributeFilter | ProcessReportCaseDurationFilter |
            ProcessReportSequenceDurationFilter | ProcessReportSequenceFilter]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | list[ProcessReportActivityDurationFilter | ProcessReportActivityFilter | ProcessReportAttributeFilter | ProcessReportCaseDurationFilter | ProcessReportSequenceDurationFilter | ProcessReportSequenceFilter]]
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
    body: list[
        ProcessReportActivityDurationFilter
        | ProcessReportActivityFilter
        | ProcessReportAttributeFilter
        | ProcessReportCaseDurationFilter
        | ProcessReportSequenceDurationFilter
        | ProcessReportSequenceFilter
    ],
    x_appian_api_version: str,
) -> (
    ErrorResponse
    | list[
        ProcessReportActivityDurationFilter
        | ProcessReportActivityFilter
        | ProcessReportAttributeFilter
        | ProcessReportCaseDurationFilter
        | ProcessReportSequenceDurationFilter
        | ProcessReportSequenceFilter
    ]
    | None
):
    """Replace the process data filters on a Report

     Full replacement of the process data filters on a Report.
    Only valid for reports with reportType=PROCESS_KPI.
    Requires Business Process Viewer access to the report's Business Process.

    Args:
        appian_id (str):
        x_appian_api_version (str):  Example: 2026-01-08.
        body (list[ProcessReportActivityDurationFilter | ProcessReportActivityFilter |
            ProcessReportAttributeFilter | ProcessReportCaseDurationFilter |
            ProcessReportSequenceDurationFilter | ProcessReportSequenceFilter]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | list[ProcessReportActivityDurationFilter | ProcessReportActivityFilter | ProcessReportAttributeFilter | ProcessReportCaseDurationFilter | ProcessReportSequenceDurationFilter | ProcessReportSequenceFilter]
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
    body: list[
        ProcessReportActivityDurationFilter
        | ProcessReportActivityFilter
        | ProcessReportAttributeFilter
        | ProcessReportCaseDurationFilter
        | ProcessReportSequenceDurationFilter
        | ProcessReportSequenceFilter
    ],
    x_appian_api_version: str,
) -> Response[
    ErrorResponse
    | list[
        ProcessReportActivityDurationFilter
        | ProcessReportActivityFilter
        | ProcessReportAttributeFilter
        | ProcessReportCaseDurationFilter
        | ProcessReportSequenceDurationFilter
        | ProcessReportSequenceFilter
    ]
]:
    """Replace the process data filters on a Report

     Full replacement of the process data filters on a Report.
    Only valid for reports with reportType=PROCESS_KPI.
    Requires Business Process Viewer access to the report's Business Process.

    Args:
        appian_id (str):
        x_appian_api_version (str):  Example: 2026-01-08.
        body (list[ProcessReportActivityDurationFilter | ProcessReportActivityFilter |
            ProcessReportAttributeFilter | ProcessReportCaseDurationFilter |
            ProcessReportSequenceDurationFilter | ProcessReportSequenceFilter]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | list[ProcessReportActivityDurationFilter | ProcessReportActivityFilter | ProcessReportAttributeFilter | ProcessReportCaseDurationFilter | ProcessReportSequenceDurationFilter | ProcessReportSequenceFilter]]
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
    body: list[
        ProcessReportActivityDurationFilter
        | ProcessReportActivityFilter
        | ProcessReportAttributeFilter
        | ProcessReportCaseDurationFilter
        | ProcessReportSequenceDurationFilter
        | ProcessReportSequenceFilter
    ],
    x_appian_api_version: str,
) -> (
    ErrorResponse
    | list[
        ProcessReportActivityDurationFilter
        | ProcessReportActivityFilter
        | ProcessReportAttributeFilter
        | ProcessReportCaseDurationFilter
        | ProcessReportSequenceDurationFilter
        | ProcessReportSequenceFilter
    ]
    | None
):
    """Replace the process data filters on a Report

     Full replacement of the process data filters on a Report.
    Only valid for reports with reportType=PROCESS_KPI.
    Requires Business Process Viewer access to the report's Business Process.

    Args:
        appian_id (str):
        x_appian_api_version (str):  Example: 2026-01-08.
        body (list[ProcessReportActivityDurationFilter | ProcessReportActivityFilter |
            ProcessReportAttributeFilter | ProcessReportCaseDurationFilter |
            ProcessReportSequenceDurationFilter | ProcessReportSequenceFilter]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | list[ProcessReportActivityDurationFilter | ProcessReportActivityFilter | ProcessReportAttributeFilter | ProcessReportCaseDurationFilter | ProcessReportSequenceDurationFilter | ProcessReportSequenceFilter]
    """

    return (
        await asyncio_detailed(
            appian_id=appian_id,
            client=client,
            body=body,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
