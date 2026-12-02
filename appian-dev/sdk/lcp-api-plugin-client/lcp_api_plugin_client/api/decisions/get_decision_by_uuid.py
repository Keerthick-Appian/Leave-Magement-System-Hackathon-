from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.decision import Decision
from ...models.error import Error
from ...types import UNSET, Response, Unset


def _get_kwargs(
    uuid: str,
    *,
    version: str | Unset = UNSET,
    x_appian_api_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_appian_api_version, Unset):
        headers["X-Appian-Api-Version"] = x_appian_api_version

    params: dict[str, Any] = {}

    params["version"] = version

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/decisions/{uuid}".format(
            uuid=quote(str(uuid), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Decision | Error | None:
    if response.status_code == 200:
        response_200 = Decision.from_dict(response.json())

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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Decision | Error]:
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
    version: str | Unset = UNSET,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Decision | Error]:
    """Get decision by UUID

     Retrieves a decision design object (rule subtype 4) with its generated table expression, inputs, hit
    policy and the designer's input/output metadata. The legacy decision table (rule subtype 2) is
    refused under its own name, and a uuid naming anything else is refused as not a decision.
    **Implementation**: Backed by DecisionHandler.getDecision() **Note**: The `expression` carries a
    cache `versionKey` that the platform re-mints on every save, so two reads either side of any save
    differ in that key. Use `versionId` as the change token.

    Args:
        uuid (str):
        version (str | Unset):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Decision | Error]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        version=version,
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
    version: str | Unset = UNSET,
    x_appian_api_version: str | Unset = UNSET,
) -> Decision | Error | None:
    """Get decision by UUID

     Retrieves a decision design object (rule subtype 4) with its generated table expression, inputs, hit
    policy and the designer's input/output metadata. The legacy decision table (rule subtype 2) is
    refused under its own name, and a uuid naming anything else is refused as not a decision.
    **Implementation**: Backed by DecisionHandler.getDecision() **Note**: The `expression` carries a
    cache `versionKey` that the platform re-mints on every save, so two reads either side of any save
    differ in that key. Use `versionId` as the change token.

    Args:
        uuid (str):
        version (str | Unset):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Decision | Error
    """

    return sync_detailed(
        uuid=uuid,
        client=client,
        version=version,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    uuid: str,
    *,
    client: AuthenticatedClient | Client,
    version: str | Unset = UNSET,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Decision | Error]:
    """Get decision by UUID

     Retrieves a decision design object (rule subtype 4) with its generated table expression, inputs, hit
    policy and the designer's input/output metadata. The legacy decision table (rule subtype 2) is
    refused under its own name, and a uuid naming anything else is refused as not a decision.
    **Implementation**: Backed by DecisionHandler.getDecision() **Note**: The `expression` carries a
    cache `versionKey` that the platform re-mints on every save, so two reads either side of any save
    differ in that key. Use `versionId` as the change token.

    Args:
        uuid (str):
        version (str | Unset):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Decision | Error]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        version=version,
        x_appian_api_version=x_appian_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    uuid: str,
    *,
    client: AuthenticatedClient | Client,
    version: str | Unset = UNSET,
    x_appian_api_version: str | Unset = UNSET,
) -> Decision | Error | None:
    """Get decision by UUID

     Retrieves a decision design object (rule subtype 4) with its generated table expression, inputs, hit
    policy and the designer's input/output metadata. The legacy decision table (rule subtype 2) is
    refused under its own name, and a uuid naming anything else is refused as not a decision.
    **Implementation**: Backed by DecisionHandler.getDecision() **Note**: The `expression` carries a
    cache `versionKey` that the platform re-mints on every save, so two reads either side of any save
    differ in that key. Use `versionId` as the change token.

    Args:
        uuid (str):
        version (str | Unset):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Decision | Error
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            client=client,
            version=version,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
