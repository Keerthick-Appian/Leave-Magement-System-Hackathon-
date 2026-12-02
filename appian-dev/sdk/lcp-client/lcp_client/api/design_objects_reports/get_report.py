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
from ...types import UNSET, Response, Unset


def _get_kwargs(
    appian_id: str,
    *,
    expand: str | Unset = UNSET,
    x_appian_api_version: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["X-Appian-Api-Version"] = x_appian_api_version

    params: dict[str, Any] = {}

    params["expand"] = expand

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/design-objects/reports/{appian_id}".format(
            appian_id=quote(str(appian_id), safe=""),
        ),
        "params": params,
    }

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
    expand: str | Unset = UNSET,
    x_appian_api_version: str,
) -> Response[DatasetReport | ProcessKPIReport | ProcessReport | ErrorResponse]:
    """Get a report by Appian ID

     Retrieve a report. By default returns only core properties. Use the 'expand'
    parameter to also return sub-resources, as documented below.

    Args:
        appian_id (str):
        expand (str | Unset):
        x_appian_api_version (str):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DatasetReport | ProcessKPIReport | ProcessReport | ErrorResponse]
    """

    kwargs = _get_kwargs(
        appian_id=appian_id,
        expand=expand,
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
    expand: str | Unset = UNSET,
    x_appian_api_version: str,
) -> DatasetReport | ProcessKPIReport | ProcessReport | ErrorResponse | None:
    """Get a report by Appian ID

     Retrieve a report. By default returns only core properties. Use the 'expand'
    parameter to also return sub-resources, as documented below.

    Args:
        appian_id (str):
        expand (str | Unset):
        x_appian_api_version (str):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DatasetReport | ProcessKPIReport | ProcessReport | ErrorResponse
    """

    return sync_detailed(
        appian_id=appian_id,
        client=client,
        expand=expand,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    appian_id: str,
    *,
    client: AuthenticatedClient,
    expand: str | Unset = UNSET,
    x_appian_api_version: str,
) -> Response[DatasetReport | ProcessKPIReport | ProcessReport | ErrorResponse]:
    """Get a report by Appian ID

     Retrieve a report. By default returns only core properties. Use the 'expand'
    parameter to also return sub-resources, as documented below.

    Args:
        appian_id (str):
        expand (str | Unset):
        x_appian_api_version (str):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DatasetReport | ProcessKPIReport | ProcessReport | ErrorResponse]
    """

    kwargs = _get_kwargs(
        appian_id=appian_id,
        expand=expand,
        x_appian_api_version=x_appian_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    appian_id: str,
    *,
    client: AuthenticatedClient,
    expand: str | Unset = UNSET,
    x_appian_api_version: str,
) -> DatasetReport | ProcessKPIReport | ProcessReport | ErrorResponse | None:
    """Get a report by Appian ID

     Retrieve a report. By default returns only core properties. Use the 'expand'
    parameter to also return sub-resources, as documented below.

    Args:
        appian_id (str):
        expand (str | Unset):
        x_appian_api_version (str):  Example: 2026-01-08.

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
            expand=expand,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
