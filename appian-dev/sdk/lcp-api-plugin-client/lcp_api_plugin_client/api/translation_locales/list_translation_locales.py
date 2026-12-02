from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.list_translation_locales_response_200 import ListTranslationLocalesResponse200
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    x_appian_api_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_appian_api_version, Unset):
        headers["X-Appian-Api-Version"] = x_appian_api_version

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/translation-locales",
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | ListTranslationLocalesResponse200 | None:
    if response.status_code == 200:
        response_200 = ListTranslationLocalesResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())

        return response_403

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | ListTranslationLocalesResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | ListTranslationLocalesResponse200]:
    """List translation locales

     Returns all translation locales configured in the Appian environment. Call this first to discover
    available IETF language tags (e.g. "en-US", "fr-FR") before creating or updating translation sets.

    Args:
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListTranslationLocalesResponse200]
    """

    kwargs = _get_kwargs(
        x_appian_api_version=x_appian_api_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | ListTranslationLocalesResponse200 | None:
    """List translation locales

     Returns all translation locales configured in the Appian environment. Call this first to discover
    available IETF language tags (e.g. "en-US", "fr-FR") before creating or updating translation sets.

    Args:
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListTranslationLocalesResponse200
    """

    return sync_detailed(
        client=client,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | ListTranslationLocalesResponse200]:
    """List translation locales

     Returns all translation locales configured in the Appian environment. Call this first to discover
    available IETF language tags (e.g. "en-US", "fr-FR") before creating or updating translation sets.

    Args:
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListTranslationLocalesResponse200]
    """

    kwargs = _get_kwargs(
        x_appian_api_version=x_appian_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | ListTranslationLocalesResponse200 | None:
    """List translation locales

     Returns all translation locales configured in the Appian environment. Call this first to discover
    available IETF language tags (e.g. "en-US", "fr-FR") before creating or updating translation sets.

    Args:
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListTranslationLocalesResponse200
    """

    return (
        await asyncio_detailed(
            client=client,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
