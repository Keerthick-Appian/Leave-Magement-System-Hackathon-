from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.tempo_report import TempoReport
from ...models.update_tempo_report_request import UpdateTempoReportRequest
from ...types import UNSET, Response, Unset


def _get_kwargs(
    uuid: str,
    *,
    body: UpdateTempoReportRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_appian_api_version, Unset):
        headers["X-Appian-Api-Version"] = x_appian_api_version

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/tempo-reports/{uuid}".format(
            uuid=quote(str(uuid), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | TempoReport | None:
    if response.status_code == 200:
        response_200 = TempoReport.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())

        return response_404

    if response.status_code == 409:
        response_409 = Error.from_dict(response.json())

        return response_409

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())

        return response_500

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | TempoReport]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    uuid: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateTempoReportRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | TempoReport]:
    """Update a tempo report

     Updates an existing tempo report design object.

    **Implementation**: Backed by TempoReportHandler.updateTempoReport()

    **Partial update**: omitted fields keep their current values. Pass `description: ""` to clear a
    description; `name`, `urlStub` and `uiExpr` cannot be cleared because the stored columns are not
    nullable.

    **`isTaskReport` is refused.** The stored column is not updatable, so a tempo report cannot become a
    task report.

    **Optimistic concurrency**: pass the `versionId` from a GET to be refused with a 409 if the report
    changed in the meantime. Every successful write mints a new `versionId`, and the response carries
    it, so a caller making a second write does not need to re-read.

    **Changing `urlStub` changes the report's web address**, which is user-visible and may be
    bookmarked. Omit it to keep the current one. A new stub must be unique across the environment; a
    duplicate is refused.

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (UpdateTempoReportRequest): Request body for updating a tempo report. Every field is
            optional and an omitted field keeps its current value. isTaskReport is refused: a report's
            kind is fixed at creation. A field not listed here is refused with a 400, not ignored, so
            a body read from a GET cannot be sent back unchanged: send only the fields to change.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | TempoReport]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        body=body,
        x_appian_api_version=x_appian_api_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    uuid: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateTempoReportRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | TempoReport | None:
    """Update a tempo report

     Updates an existing tempo report design object.

    **Implementation**: Backed by TempoReportHandler.updateTempoReport()

    **Partial update**: omitted fields keep their current values. Pass `description: ""` to clear a
    description; `name`, `urlStub` and `uiExpr` cannot be cleared because the stored columns are not
    nullable.

    **`isTaskReport` is refused.** The stored column is not updatable, so a tempo report cannot become a
    task report.

    **Optimistic concurrency**: pass the `versionId` from a GET to be refused with a 409 if the report
    changed in the meantime. Every successful write mints a new `versionId`, and the response carries
    it, so a caller making a second write does not need to re-read.

    **Changing `urlStub` changes the report's web address**, which is user-visible and may be
    bookmarked. Omit it to keep the current one. A new stub must be unique across the environment; a
    duplicate is refused.

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (UpdateTempoReportRequest): Request body for updating a tempo report. Every field is
            optional and an omitted field keeps its current value. isTaskReport is refused: a report's
            kind is fixed at creation. A field not listed here is refused with a 400, not ignored, so
            a body read from a GET cannot be sent back unchanged: send only the fields to change.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | TempoReport
    """

    return sync_detailed(
        uuid=uuid,
        client=client,
        body=body,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    uuid: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateTempoReportRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | TempoReport]:
    """Update a tempo report

     Updates an existing tempo report design object.

    **Implementation**: Backed by TempoReportHandler.updateTempoReport()

    **Partial update**: omitted fields keep their current values. Pass `description: ""` to clear a
    description; `name`, `urlStub` and `uiExpr` cannot be cleared because the stored columns are not
    nullable.

    **`isTaskReport` is refused.** The stored column is not updatable, so a tempo report cannot become a
    task report.

    **Optimistic concurrency**: pass the `versionId` from a GET to be refused with a 409 if the report
    changed in the meantime. Every successful write mints a new `versionId`, and the response carries
    it, so a caller making a second write does not need to re-read.

    **Changing `urlStub` changes the report's web address**, which is user-visible and may be
    bookmarked. Omit it to keep the current one. A new stub must be unique across the environment; a
    duplicate is refused.

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (UpdateTempoReportRequest): Request body for updating a tempo report. Every field is
            optional and an omitted field keeps its current value. isTaskReport is refused: a report's
            kind is fixed at creation. A field not listed here is refused with a 400, not ignored, so
            a body read from a GET cannot be sent back unchanged: send only the fields to change.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | TempoReport]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        body=body,
        x_appian_api_version=x_appian_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    uuid: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateTempoReportRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | TempoReport | None:
    """Update a tempo report

     Updates an existing tempo report design object.

    **Implementation**: Backed by TempoReportHandler.updateTempoReport()

    **Partial update**: omitted fields keep their current values. Pass `description: ""` to clear a
    description; `name`, `urlStub` and `uiExpr` cannot be cleared because the stored columns are not
    nullable.

    **`isTaskReport` is refused.** The stored column is not updatable, so a tempo report cannot become a
    task report.

    **Optimistic concurrency**: pass the `versionId` from a GET to be refused with a 409 if the report
    changed in the meantime. Every successful write mints a new `versionId`, and the response carries
    it, so a caller making a second write does not need to re-read.

    **Changing `urlStub` changes the report's web address**, which is user-visible and may be
    bookmarked. Omit it to keep the current one. A new stub must be unique across the environment; a
    duplicate is refused.

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (UpdateTempoReportRequest): Request body for updating a tempo report. Every field is
            optional and an omitted field keeps its current value. isTaskReport is refused: a report's
            kind is fixed at creation. A field not listed here is refused with a 400, not ignored, so
            a body read from a GET cannot be sent back unchanged: send only the fields to change.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | TempoReport
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            client=client,
            body=body,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
