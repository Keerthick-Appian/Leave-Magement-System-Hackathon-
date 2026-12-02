from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.create_translation_string_request import CreateTranslationStringRequest
from ...models.error import Error
from ...models.translation_string_detail import TranslationStringDetail
from ...types import UNSET, Response, Unset


def _get_kwargs(
    uuid: str,
    *,
    body: list[CreateTranslationStringRequest],
    x_appian_api_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_appian_api_version, Unset):
        headers["X-Appian-Api-Version"] = x_appian_api_version

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/translation-sets/{uuid}/strings".format(
            uuid=quote(str(uuid), safe=""),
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
) -> Error | list[TranslationStringDetail] | None:
    if response.status_code == 201:
        response_201 = []
        _response_201 = response.json()
        for response_201_item_data in _response_201:
            response_201_item = TranslationStringDetail.from_dict(response_201_item_data)

            response_201.append(response_201_item)

        return response_201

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


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | list[TranslationStringDetail]]:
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
    body: list[CreateTranslationStringRequest],
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | list[TranslationStringDetail]]:
    """Create translation strings (bulk)

     Creates one or more translation strings in the given set. The key is the developer identifier used
    in translation!Key() SAIL expressions. Values is a map of locale tag to translated text. The default
    locale value is required. Variables like {name} are auto-extracted from translated text. All items
    are validated upfront before any are persisted.

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (list[CreateTranslationStringRequest]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | list[TranslationStringDetail]]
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
    body: list[CreateTranslationStringRequest],
    x_appian_api_version: str | Unset = UNSET,
) -> Error | list[TranslationStringDetail] | None:
    """Create translation strings (bulk)

     Creates one or more translation strings in the given set. The key is the developer identifier used
    in translation!Key() SAIL expressions. Values is a map of locale tag to translated text. The default
    locale value is required. Variables like {name} are auto-extracted from translated text. All items
    are validated upfront before any are persisted.

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (list[CreateTranslationStringRequest]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | list[TranslationStringDetail]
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
    body: list[CreateTranslationStringRequest],
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | list[TranslationStringDetail]]:
    """Create translation strings (bulk)

     Creates one or more translation strings in the given set. The key is the developer identifier used
    in translation!Key() SAIL expressions. Values is a map of locale tag to translated text. The default
    locale value is required. Variables like {name} are auto-extracted from translated text. All items
    are validated upfront before any are persisted.

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (list[CreateTranslationStringRequest]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | list[TranslationStringDetail]]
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
    body: list[CreateTranslationStringRequest],
    x_appian_api_version: str | Unset = UNSET,
) -> Error | list[TranslationStringDetail] | None:
    """Create translation strings (bulk)

     Creates one or more translation strings in the given set. The key is the developer identifier used
    in translation!Key() SAIL expressions. Values is a map of locale tag to translated text. The default
    locale value is required. Variables like {name} are auto-extracted from translated text. All items
    are validated upfront before any are persisted.

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (list[CreateTranslationStringRequest]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | list[TranslationStringDetail]
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            client=client,
            body=body,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
