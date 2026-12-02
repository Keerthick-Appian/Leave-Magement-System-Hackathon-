from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.report_process_column import ReportProcessColumn
from ...types import Response


def _get_kwargs(
    appian_id: str,
    *,
    body: list[ReportProcessColumn],
    x_appian_api_version: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["X-Appian-Api-Version"] = x_appian_api_version

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/design-objects/reports/{appian_id}/process/columns".format(
            appian_id=quote(str(appian_id), safe=""),
        ),
    }

    _kwargs["json"] = []
    for body_item_data in body:
        body_item = body_item_data.to_dict()
        _kwargs["json"].append(body_item)

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | list[ReportProcessColumn] | None:
    if response.status_code == 201:
        response_201 = []
        _response_201 = response.json()
        for response_201_item_data in _response_201:
            response_201_item = ReportProcessColumn.from_dict(response_201_item_data)

            response_201.append(response_201_item)

        return response_201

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
) -> Response[ErrorResponse | list[ReportProcessColumn]]:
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
    body: list[ReportProcessColumn],
    x_appian_api_version: str,
) -> Response[ErrorResponse | list[ReportProcessColumn]]:
    """Add columns to a Process report

     NOT ENABLED YET — Append columns to a Process report's existing column configuration.
    Only valid for reports with reportType=PROCESS.

    Args:
        appian_id (str):
        x_appian_api_version (str):  Example: 2026-01-08.
        body (list[ReportProcessColumn]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | list[ReportProcessColumn]]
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
    body: list[ReportProcessColumn],
    x_appian_api_version: str,
) -> ErrorResponse | list[ReportProcessColumn] | None:
    """Add columns to a Process report

     NOT ENABLED YET — Append columns to a Process report's existing column configuration.
    Only valid for reports with reportType=PROCESS.

    Args:
        appian_id (str):
        x_appian_api_version (str):  Example: 2026-01-08.
        body (list[ReportProcessColumn]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | list[ReportProcessColumn]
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
    body: list[ReportProcessColumn],
    x_appian_api_version: str,
) -> Response[ErrorResponse | list[ReportProcessColumn]]:
    """Add columns to a Process report

     NOT ENABLED YET — Append columns to a Process report's existing column configuration.
    Only valid for reports with reportType=PROCESS.

    Args:
        appian_id (str):
        x_appian_api_version (str):  Example: 2026-01-08.
        body (list[ReportProcessColumn]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | list[ReportProcessColumn]]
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
    body: list[ReportProcessColumn],
    x_appian_api_version: str,
) -> ErrorResponse | list[ReportProcessColumn] | None:
    """Add columns to a Process report

     NOT ENABLED YET — Append columns to a Process report's existing column configuration.
    Only valid for reports with reportType=PROCESS.

    Args:
        appian_id (str):
        x_appian_api_version (str):  Example: 2026-01-08.
        body (list[ReportProcessColumn]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | list[ReportProcessColumn]
    """

    return (
        await asyncio_detailed(
            appian_id=appian_id,
            client=client,
            body=body,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
