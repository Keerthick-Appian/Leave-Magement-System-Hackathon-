from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.create_translation_set_request import CreateTranslationSetRequest
from ...models.error import Error
from ...models.translation_set_detail import TranslationSetDetail
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: CreateTranslationSetRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_appian_api_version, Unset):
        headers["X-Appian-Api-Version"] = x_appian_api_version

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/translation-sets",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | TranslationSetDetail | None:
    if response.status_code == 201:
        response_201 = TranslationSetDetail.from_dict(response.json())

        return response_201

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())

        return response_403

    if response.status_code == 409:
        response_409 = Error.from_dict(response.json())

        return response_409

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | TranslationSetDetail]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CreateTranslationSetRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | TranslationSetDetail]:
    """Create a translation set

     Creates a new translation set. The defaultLocale must be an IETF tag (e.g. "en-US") from the list
    returned by listTranslationLocales. enabledLocales must include the defaultLocale.

    Args:
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (CreateTranslationSetRequest): Request body for creating a translation set.

            Two forms share this route, told apart by whether the body carries `strings`. With
            `strings` (even `[]`) it is a whole-set create — the set and every string in it in one
            request, because a string is not addressable on its own (see `TranslationSet`) — and the
            201 answers with the set exactly as `POST /objects/batch` serves it (`TranslationSet`).
            Without `strings` the set is created empty, strings are added through `POST /translation-
            sets/{uuid}/strings`, and the 201 answers with the `TranslationSetDetail` summary, which
            carries `versionUuid` and `stringCount`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | TranslationSetDetail]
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
    body: CreateTranslationSetRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | TranslationSetDetail | None:
    """Create a translation set

     Creates a new translation set. The defaultLocale must be an IETF tag (e.g. "en-US") from the list
    returned by listTranslationLocales. enabledLocales must include the defaultLocale.

    Args:
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (CreateTranslationSetRequest): Request body for creating a translation set.

            Two forms share this route, told apart by whether the body carries `strings`. With
            `strings` (even `[]`) it is a whole-set create — the set and every string in it in one
            request, because a string is not addressable on its own (see `TranslationSet`) — and the
            201 answers with the set exactly as `POST /objects/batch` serves it (`TranslationSet`).
            Without `strings` the set is created empty, strings are added through `POST /translation-
            sets/{uuid}/strings`, and the 201 answers with the `TranslationSetDetail` summary, which
            carries `versionUuid` and `stringCount`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | TranslationSetDetail
    """

    return sync_detailed(
        client=client,
        body=body,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CreateTranslationSetRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | TranslationSetDetail]:
    """Create a translation set

     Creates a new translation set. The defaultLocale must be an IETF tag (e.g. "en-US") from the list
    returned by listTranslationLocales. enabledLocales must include the defaultLocale.

    Args:
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (CreateTranslationSetRequest): Request body for creating a translation set.

            Two forms share this route, told apart by whether the body carries `strings`. With
            `strings` (even `[]`) it is a whole-set create — the set and every string in it in one
            request, because a string is not addressable on its own (see `TranslationSet`) — and the
            201 answers with the set exactly as `POST /objects/batch` serves it (`TranslationSet`).
            Without `strings` the set is created empty, strings are added through `POST /translation-
            sets/{uuid}/strings`, and the 201 answers with the `TranslationSetDetail` summary, which
            carries `versionUuid` and `stringCount`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | TranslationSetDetail]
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
    body: CreateTranslationSetRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | TranslationSetDetail | None:
    """Create a translation set

     Creates a new translation set. The defaultLocale must be an IETF tag (e.g. "en-US") from the list
    returned by listTranslationLocales. enabledLocales must include the defaultLocale.

    Args:
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (CreateTranslationSetRequest): Request body for creating a translation set.

            Two forms share this route, told apart by whether the body carries `strings`. With
            `strings` (even `[]`) it is a whole-set create — the set and every string in it in one
            request, because a string is not addressable on its own (see `TranslationSet`) — and the
            201 answers with the set exactly as `POST /objects/batch` serves it (`TranslationSet`).
            Without `strings` the set is created empty, strings are added through `POST /translation-
            sets/{uuid}/strings`, and the 201 answers with the `TranslationSetDetail` summary, which
            carries `versionUuid` and `stringCount`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | TranslationSetDetail
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
