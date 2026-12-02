from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.tempo_report import TempoReport
from ...types import UNSET, Response, Unset


def _get_kwargs(
    uuid: str,
    *,
    x_appian_api_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_appian_api_version, Unset):
        headers["X-Appian-Api-Version"] = x_appian_api_version

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/tempo-reports/{uuid}".format(
            uuid=quote(str(uuid), safe=""),
        ),
    }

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
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | TempoReport]:
    """Get tempo report by UUID

     Retrieves a specific tempo report by its UUID.

    **Implementation**: Backed by TempoReportHandler.getTempoReport()

    **There is no `version` parameter.** A tempo report carries no numbered history — the platform
    refuses a version query on one outright — so `versionId` is a token for optimistic concurrency on
    PUT and DELETE and is the only version the object has.

    **A uuid naming a task report is a 404**, not a 200 over an object of the other kind, and the
    refusal says which kind it found: the two share a table, so "not found" alone would read as a bug to
    a caller who can see that uuid on a site page.

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | TempoReport]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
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
    x_appian_api_version: str | Unset = UNSET,
) -> Error | TempoReport | None:
    """Get tempo report by UUID

     Retrieves a specific tempo report by its UUID.

    **Implementation**: Backed by TempoReportHandler.getTempoReport()

    **There is no `version` parameter.** A tempo report carries no numbered history — the platform
    refuses a version query on one outright — so `versionId` is a token for optimistic concurrency on
    PUT and DELETE and is the only version the object has.

    **A uuid naming a task report is a 404**, not a 200 over an object of the other kind, and the
    refusal says which kind it found: the two share a table, so "not found" alone would read as a bug to
    a caller who can see that uuid on a site page.

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | TempoReport
    """

    return sync_detailed(
        uuid=uuid,
        client=client,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    uuid: str,
    *,
    client: AuthenticatedClient | Client,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | TempoReport]:
    """Get tempo report by UUID

     Retrieves a specific tempo report by its UUID.

    **Implementation**: Backed by TempoReportHandler.getTempoReport()

    **There is no `version` parameter.** A tempo report carries no numbered history — the platform
    refuses a version query on one outright — so `versionId` is a token for optimistic concurrency on
    PUT and DELETE and is the only version the object has.

    **A uuid naming a task report is a 404**, not a 200 over an object of the other kind, and the
    refusal says which kind it found: the two share a table, so "not found" alone would read as a bug to
    a caller who can see that uuid on a site page.

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | TempoReport]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        x_appian_api_version=x_appian_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    uuid: str,
    *,
    client: AuthenticatedClient | Client,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | TempoReport | None:
    """Get tempo report by UUID

     Retrieves a specific tempo report by its UUID.

    **Implementation**: Backed by TempoReportHandler.getTempoReport()

    **There is no `version` parameter.** A tempo report carries no numbered history — the platform
    refuses a version query on one outright — so `versionId` is a token for optimistic concurrency on
    PUT and DELETE and is the only version the object has.

    **A uuid naming a task report is a 404**, not a 200 over an object of the other kind, and the
    refusal says which kind it found: the two share a table, so "not found" alone would read as a bug to
    a caller who can see that uuid on a site page.

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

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
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
