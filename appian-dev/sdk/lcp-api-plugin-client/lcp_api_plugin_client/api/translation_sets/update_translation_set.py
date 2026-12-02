from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.translation_set_detail import TranslationSetDetail
from ...models.update_translation_set_request import UpdateTranslationSetRequest
from ...types import UNSET, Response, Unset


def _get_kwargs(
    uuid: str,
    *,
    body: UpdateTranslationSetRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_appian_api_version, Unset):
        headers["X-Appian-Api-Version"] = x_appian_api_version

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/translation-sets/{uuid}".format(
            uuid=quote(str(uuid), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | TranslationSetDetail | None:
    if response.status_code == 200:
        response_200 = TranslationSetDetail.from_dict(response.json())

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
    uuid: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateTranslationSetRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | TranslationSetDetail]:
    """Update a translation set

     Updates an existing translation set. Only provided fields are changed. The defaultLocale cannot be
    changed after creation. WARNING: Removing a locale from enabledLocales will delete all translated
    values for that locale.

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (UpdateTranslationSetRequest): Request body for updating a translation set. Every
            field is optional and an omitted field keeps its current value — except `strings`, which
            is the whole list and not a patch.

            Whether the body carries `strings` decides both what is written and what is answered. With
            `strings` (even `[]`) it is a whole-set write answered with `TranslationSet`, as `POST
            /objects/batch` serves it. Without `strings` the strings are left alone — manage them
            through `/translation-sets/{uuid}/strings` — and the answer is the `TranslationSetDetail`
            summary.

            `strings` is reconciled: a string the list repeats unchanged is not written at all, one
            that differs is updated, one carrying a uuid the set does not hold is created at that
            uuid, and one the list omits is deleted. The first of those is load-bearing rather than an
            optimisation — a write replaces a string's variable rows and mints uuids for them, and a
            reference literal's third segment addresses those uuids, so rewriting every string on
            every edit would break every variable reference in the set each time one word changed
            anywhere in it. Omitting `strings` entirely leaves them alone; sending `[]` deletes them
            all.

            Locale changes are applied in the order that makes them possible: a locale is enabled
            before the strings that use it are written, and the default locale is moved afterwards.
            That is what lets "add a locale, translate every string into it, and make it the default"
            be one request — the platform refuses a default-locale change while any string lacks a
            value in the new locale, so any other order would make that end state unreachable.

            A locale this environment cannot name is preserved. Such a locale is omitted from a read,
            so it cannot be in this body, so its absence here is not taken as a request to remove it —
            neither from `enabledLocales` nor from any string's `values`.

            Concurrency is opt-in: send the `versionUuid` from `GET /translation-sets/{uuid}` and a
            set changed since is refused with a 409. Without it the update overwrites unconditionally.
            The platform rotates the token on every write, strings included, and the whole-set answer
            does not carry it.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | TranslationSetDetail]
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
    body: UpdateTranslationSetRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | TranslationSetDetail | None:
    """Update a translation set

     Updates an existing translation set. Only provided fields are changed. The defaultLocale cannot be
    changed after creation. WARNING: Removing a locale from enabledLocales will delete all translated
    values for that locale.

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (UpdateTranslationSetRequest): Request body for updating a translation set. Every
            field is optional and an omitted field keeps its current value — except `strings`, which
            is the whole list and not a patch.

            Whether the body carries `strings` decides both what is written and what is answered. With
            `strings` (even `[]`) it is a whole-set write answered with `TranslationSet`, as `POST
            /objects/batch` serves it. Without `strings` the strings are left alone — manage them
            through `/translation-sets/{uuid}/strings` — and the answer is the `TranslationSetDetail`
            summary.

            `strings` is reconciled: a string the list repeats unchanged is not written at all, one
            that differs is updated, one carrying a uuid the set does not hold is created at that
            uuid, and one the list omits is deleted. The first of those is load-bearing rather than an
            optimisation — a write replaces a string's variable rows and mints uuids for them, and a
            reference literal's third segment addresses those uuids, so rewriting every string on
            every edit would break every variable reference in the set each time one word changed
            anywhere in it. Omitting `strings` entirely leaves them alone; sending `[]` deletes them
            all.

            Locale changes are applied in the order that makes them possible: a locale is enabled
            before the strings that use it are written, and the default locale is moved afterwards.
            That is what lets "add a locale, translate every string into it, and make it the default"
            be one request — the platform refuses a default-locale change while any string lacks a
            value in the new locale, so any other order would make that end state unreachable.

            A locale this environment cannot name is preserved. Such a locale is omitted from a read,
            so it cannot be in this body, so its absence here is not taken as a request to remove it —
            neither from `enabledLocales` nor from any string's `values`.

            Concurrency is opt-in: send the `versionUuid` from `GET /translation-sets/{uuid}` and a
            set changed since is refused with a 409. Without it the update overwrites unconditionally.
            The platform rotates the token on every write, strings included, and the whole-set answer
            does not carry it.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | TranslationSetDetail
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
    body: UpdateTranslationSetRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | TranslationSetDetail]:
    """Update a translation set

     Updates an existing translation set. Only provided fields are changed. The defaultLocale cannot be
    changed after creation. WARNING: Removing a locale from enabledLocales will delete all translated
    values for that locale.

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (UpdateTranslationSetRequest): Request body for updating a translation set. Every
            field is optional and an omitted field keeps its current value — except `strings`, which
            is the whole list and not a patch.

            Whether the body carries `strings` decides both what is written and what is answered. With
            `strings` (even `[]`) it is a whole-set write answered with `TranslationSet`, as `POST
            /objects/batch` serves it. Without `strings` the strings are left alone — manage them
            through `/translation-sets/{uuid}/strings` — and the answer is the `TranslationSetDetail`
            summary.

            `strings` is reconciled: a string the list repeats unchanged is not written at all, one
            that differs is updated, one carrying a uuid the set does not hold is created at that
            uuid, and one the list omits is deleted. The first of those is load-bearing rather than an
            optimisation — a write replaces a string's variable rows and mints uuids for them, and a
            reference literal's third segment addresses those uuids, so rewriting every string on
            every edit would break every variable reference in the set each time one word changed
            anywhere in it. Omitting `strings` entirely leaves them alone; sending `[]` deletes them
            all.

            Locale changes are applied in the order that makes them possible: a locale is enabled
            before the strings that use it are written, and the default locale is moved afterwards.
            That is what lets "add a locale, translate every string into it, and make it the default"
            be one request — the platform refuses a default-locale change while any string lacks a
            value in the new locale, so any other order would make that end state unreachable.

            A locale this environment cannot name is preserved. Such a locale is omitted from a read,
            so it cannot be in this body, so its absence here is not taken as a request to remove it —
            neither from `enabledLocales` nor from any string's `values`.

            Concurrency is opt-in: send the `versionUuid` from `GET /translation-sets/{uuid}` and a
            set changed since is refused with a 409. Without it the update overwrites unconditionally.
            The platform rotates the token on every write, strings included, and the whole-set answer
            does not carry it.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | TranslationSetDetail]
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
    body: UpdateTranslationSetRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | TranslationSetDetail | None:
    """Update a translation set

     Updates an existing translation set. Only provided fields are changed. The defaultLocale cannot be
    changed after creation. WARNING: Removing a locale from enabledLocales will delete all translated
    values for that locale.

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (UpdateTranslationSetRequest): Request body for updating a translation set. Every
            field is optional and an omitted field keeps its current value — except `strings`, which
            is the whole list and not a patch.

            Whether the body carries `strings` decides both what is written and what is answered. With
            `strings` (even `[]`) it is a whole-set write answered with `TranslationSet`, as `POST
            /objects/batch` serves it. Without `strings` the strings are left alone — manage them
            through `/translation-sets/{uuid}/strings` — and the answer is the `TranslationSetDetail`
            summary.

            `strings` is reconciled: a string the list repeats unchanged is not written at all, one
            that differs is updated, one carrying a uuid the set does not hold is created at that
            uuid, and one the list omits is deleted. The first of those is load-bearing rather than an
            optimisation — a write replaces a string's variable rows and mints uuids for them, and a
            reference literal's third segment addresses those uuids, so rewriting every string on
            every edit would break every variable reference in the set each time one word changed
            anywhere in it. Omitting `strings` entirely leaves them alone; sending `[]` deletes them
            all.

            Locale changes are applied in the order that makes them possible: a locale is enabled
            before the strings that use it are written, and the default locale is moved afterwards.
            That is what lets "add a locale, translate every string into it, and make it the default"
            be one request — the platform refuses a default-locale change while any string lacks a
            value in the new locale, so any other order would make that end state unreachable.

            A locale this environment cannot name is preserved. Such a locale is omitted from a read,
            so it cannot be in this body, so its absence here is not taken as a request to remove it —
            neither from `enabledLocales` nor from any string's `values`.

            Concurrency is opt-in: send the `versionUuid` from `GET /translation-sets/{uuid}` and a
            set changed since is refused with a 409. Without it the update overwrites unconditionally.
            The platform rotates the token on every write, strings included, and the whole-set answer
            does not carry it.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | TranslationSetDetail
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            client=client,
            body=body,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
