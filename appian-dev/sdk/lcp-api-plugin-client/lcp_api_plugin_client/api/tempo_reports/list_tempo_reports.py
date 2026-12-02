from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.paginated_tempo_report_list import PaginatedTempoReportList
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    query: str | Unset = UNSET,
    limit: int | Unset = 50,
    offset: int | Unset = 0,
    x_appian_api_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_appian_api_version, Unset):
        headers["X-Appian-Api-Version"] = x_appian_api_version

    params: dict[str, Any] = {}

    params["query"] = query

    params["limit"] = limit

    params["offset"] = offset

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/tempo-reports",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | PaginatedTempoReportList | None:
    if response.status_code == 200:
        response_200 = PaginatedTempoReportList.from_dict(response.json())

        return response_200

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


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | PaginatedTempoReportList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    query: str | Unset = UNSET,
    limit: int | Unset = 50,
    offset: int | Unset = 0,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | PaginatedTempoReportList]:
    """List all tempo reports

     Retrieves a paginated list of all tempo report design objects the caller can read, with optional
    name filtering.

    A tempo report renders a single interface rule reference under a URL stub of its own. It is a legal
    site page target and a legal constant value.

    **Implementation**: Backed by TempoReportHandler.listTempoReports()

    **Task reports are excluded.** A tempo report and a task report are one stored object distinguished
    by a flag, so the listing filters on that flag rather than returning the table. `isTaskReport` is
    reported on every item nonetheless, so a caller never has to infer the kind from the route it used.

    **Search Behavior**: The query parameter filters on report name only (case-insensitive, regex
    supported). Descriptions are not searched. Filtering happens over at most 500 reports read from the
    database, so `total` is the number of matches within that bound rather than a true count of every
    matching report in the environment.

    Args:
        query (str | Unset):
        limit (int | Unset):  Default: 50.
        offset (int | Unset):  Default: 0.
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PaginatedTempoReportList]
    """

    kwargs = _get_kwargs(
        query=query,
        limit=limit,
        offset=offset,
        x_appian_api_version=x_appian_api_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    query: str | Unset = UNSET,
    limit: int | Unset = 50,
    offset: int | Unset = 0,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | PaginatedTempoReportList | None:
    """List all tempo reports

     Retrieves a paginated list of all tempo report design objects the caller can read, with optional
    name filtering.

    A tempo report renders a single interface rule reference under a URL stub of its own. It is a legal
    site page target and a legal constant value.

    **Implementation**: Backed by TempoReportHandler.listTempoReports()

    **Task reports are excluded.** A tempo report and a task report are one stored object distinguished
    by a flag, so the listing filters on that flag rather than returning the table. `isTaskReport` is
    reported on every item nonetheless, so a caller never has to infer the kind from the route it used.

    **Search Behavior**: The query parameter filters on report name only (case-insensitive, regex
    supported). Descriptions are not searched. Filtering happens over at most 500 reports read from the
    database, so `total` is the number of matches within that bound rather than a true count of every
    matching report in the environment.

    Args:
        query (str | Unset):
        limit (int | Unset):  Default: 50.
        offset (int | Unset):  Default: 0.
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PaginatedTempoReportList
    """

    return sync_detailed(
        client=client,
        query=query,
        limit=limit,
        offset=offset,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    query: str | Unset = UNSET,
    limit: int | Unset = 50,
    offset: int | Unset = 0,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | PaginatedTempoReportList]:
    """List all tempo reports

     Retrieves a paginated list of all tempo report design objects the caller can read, with optional
    name filtering.

    A tempo report renders a single interface rule reference under a URL stub of its own. It is a legal
    site page target and a legal constant value.

    **Implementation**: Backed by TempoReportHandler.listTempoReports()

    **Task reports are excluded.** A tempo report and a task report are one stored object distinguished
    by a flag, so the listing filters on that flag rather than returning the table. `isTaskReport` is
    reported on every item nonetheless, so a caller never has to infer the kind from the route it used.

    **Search Behavior**: The query parameter filters on report name only (case-insensitive, regex
    supported). Descriptions are not searched. Filtering happens over at most 500 reports read from the
    database, so `total` is the number of matches within that bound rather than a true count of every
    matching report in the environment.

    Args:
        query (str | Unset):
        limit (int | Unset):  Default: 50.
        offset (int | Unset):  Default: 0.
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PaginatedTempoReportList]
    """

    kwargs = _get_kwargs(
        query=query,
        limit=limit,
        offset=offset,
        x_appian_api_version=x_appian_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    query: str | Unset = UNSET,
    limit: int | Unset = 50,
    offset: int | Unset = 0,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | PaginatedTempoReportList | None:
    """List all tempo reports

     Retrieves a paginated list of all tempo report design objects the caller can read, with optional
    name filtering.

    A tempo report renders a single interface rule reference under a URL stub of its own. It is a legal
    site page target and a legal constant value.

    **Implementation**: Backed by TempoReportHandler.listTempoReports()

    **Task reports are excluded.** A tempo report and a task report are one stored object distinguished
    by a flag, so the listing filters on that flag rather than returning the table. `isTaskReport` is
    reported on every item nonetheless, so a caller never has to infer the kind from the route it used.

    **Search Behavior**: The query parameter filters on report name only (case-insensitive, regex
    supported). Descriptions are not searched. Filtering happens over at most 500 reports read from the
    database, so `total` is the number of matches within that bound rather than a true count of every
    matching report in the environment.

    Args:
        query (str | Unset):
        limit (int | Unset):  Default: 50.
        offset (int | Unset):  Default: 0.
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PaginatedTempoReportList
    """

    return (
        await asyncio_detailed(
            client=client,
            query=query,
            limit=limit,
            offset=offset,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
