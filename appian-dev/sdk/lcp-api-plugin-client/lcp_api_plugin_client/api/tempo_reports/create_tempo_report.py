from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.create_tempo_report_request import CreateTempoReportRequest
from ...models.error import Error
from ...models.tempo_report import TempoReport
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: CreateTempoReportRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_appian_api_version, Unset):
        headers["X-Appian-Api-Version"] = x_appian_api_version

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/tempo-reports",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | TempoReport | None:
    if response.status_code == 201:
        response_201 = TempoReport.from_dict(response.json())

        return response_201

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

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
    *,
    client: AuthenticatedClient | Client,
    body: CreateTempoReportRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | TempoReport]:
    """Create a new tempo report

     Creates a new tempo report design object.

    **Implementation**: Backed by TempoReportHandler.createTempoReport()

    **Required Fields**: name, uiExpr

    **Optional Fields**: description, urlStub, appUuid

    **The report's kind is fixed here.** A tempo report and a task report are one stored object
    discriminated by a flag whose column is not updatable, so this endpoint always creates a tempo
    report and `isTaskReport` is refused in the request body. It is reported in the response so a caller
    can tell the two kinds apart without relying on the route.

    **`uiExpr` must be a single interface rule reference** with no inputs, e.g. `rule!MyInterface()`.
    The referenced interface is validated through the same evaluation the platform uses for a site
    page's interface, so a reference that does not evaluate is refused rather than stored. An arbitrary
    expression is refused with a 400.

    **`urlStub` is generated when omitted.** The stored column is not nullable, so a report always has
    one. A supplied stub may contain only letters, numbers, dashes and underscores, and must be unique
    across the environment; a duplicate is refused.

    **`appUuid` puts the report in an application** and gives it that application's security: a report's
    roles are its own set (report administrator through viewer), not content roles. Omitting it creates
    a report visible only to its creator.

    Args:
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (CreateTempoReportRequest): Request body for creating a tempo report. isTaskReport is
            not accepted: this endpoint creates tempo reports, and the stored flag is not updatable
            afterwards. A field not listed here is refused with a 400, not ignored.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | TempoReport]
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
    client: AuthenticatedClient | Client,
    body: CreateTempoReportRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | TempoReport | None:
    """Create a new tempo report

     Creates a new tempo report design object.

    **Implementation**: Backed by TempoReportHandler.createTempoReport()

    **Required Fields**: name, uiExpr

    **Optional Fields**: description, urlStub, appUuid

    **The report's kind is fixed here.** A tempo report and a task report are one stored object
    discriminated by a flag whose column is not updatable, so this endpoint always creates a tempo
    report and `isTaskReport` is refused in the request body. It is reported in the response so a caller
    can tell the two kinds apart without relying on the route.

    **`uiExpr` must be a single interface rule reference** with no inputs, e.g. `rule!MyInterface()`.
    The referenced interface is validated through the same evaluation the platform uses for a site
    page's interface, so a reference that does not evaluate is refused rather than stored. An arbitrary
    expression is refused with a 400.

    **`urlStub` is generated when omitted.** The stored column is not nullable, so a report always has
    one. A supplied stub may contain only letters, numbers, dashes and underscores, and must be unique
    across the environment; a duplicate is refused.

    **`appUuid` puts the report in an application** and gives it that application's security: a report's
    roles are its own set (report administrator through viewer), not content roles. Omitting it creates
    a report visible only to its creator.

    Args:
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (CreateTempoReportRequest): Request body for creating a tempo report. isTaskReport is
            not accepted: this endpoint creates tempo reports, and the stored flag is not updatable
            afterwards. A field not listed here is refused with a 400, not ignored.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | TempoReport
    """

    return sync_detailed(
        client=client,
        body=body,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CreateTempoReportRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | TempoReport]:
    """Create a new tempo report

     Creates a new tempo report design object.

    **Implementation**: Backed by TempoReportHandler.createTempoReport()

    **Required Fields**: name, uiExpr

    **Optional Fields**: description, urlStub, appUuid

    **The report's kind is fixed here.** A tempo report and a task report are one stored object
    discriminated by a flag whose column is not updatable, so this endpoint always creates a tempo
    report and `isTaskReport` is refused in the request body. It is reported in the response so a caller
    can tell the two kinds apart without relying on the route.

    **`uiExpr` must be a single interface rule reference** with no inputs, e.g. `rule!MyInterface()`.
    The referenced interface is validated through the same evaluation the platform uses for a site
    page's interface, so a reference that does not evaluate is refused rather than stored. An arbitrary
    expression is refused with a 400.

    **`urlStub` is generated when omitted.** The stored column is not nullable, so a report always has
    one. A supplied stub may contain only letters, numbers, dashes and underscores, and must be unique
    across the environment; a duplicate is refused.

    **`appUuid` puts the report in an application** and gives it that application's security: a report's
    roles are its own set (report administrator through viewer), not content roles. Omitting it creates
    a report visible only to its creator.

    Args:
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (CreateTempoReportRequest): Request body for creating a tempo report. isTaskReport is
            not accepted: this endpoint creates tempo reports, and the stored flag is not updatable
            afterwards. A field not listed here is refused with a 400, not ignored.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | TempoReport]
    """

    kwargs = _get_kwargs(
        body=body,
        x_appian_api_version=x_appian_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: CreateTempoReportRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | TempoReport | None:
    """Create a new tempo report

     Creates a new tempo report design object.

    **Implementation**: Backed by TempoReportHandler.createTempoReport()

    **Required Fields**: name, uiExpr

    **Optional Fields**: description, urlStub, appUuid

    **The report's kind is fixed here.** A tempo report and a task report are one stored object
    discriminated by a flag whose column is not updatable, so this endpoint always creates a tempo
    report and `isTaskReport` is refused in the request body. It is reported in the response so a caller
    can tell the two kinds apart without relying on the route.

    **`uiExpr` must be a single interface rule reference** with no inputs, e.g. `rule!MyInterface()`.
    The referenced interface is validated through the same evaluation the platform uses for a site
    page's interface, so a reference that does not evaluate is refused rather than stored. An arbitrary
    expression is refused with a 400.

    **`urlStub` is generated when omitted.** The stored column is not nullable, so a report always has
    one. A supplied stub may contain only letters, numbers, dashes and underscores, and must be unique
    across the environment; a duplicate is refused.

    **`appUuid` puts the report in an application** and gives it that application's security: a report's
    roles are its own set (report administrator through viewer), not content roles. Omitting it creates
    a report visible only to its creator.

    Args:
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (CreateTempoReportRequest): Request body for creating a tempo report. isTaskReport is
            not accepted: this endpoint creates tempo reports, and the stored flag is not updatable
            afterwards. A field not listed here is refused with a 400, not ignored.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | TempoReport
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
