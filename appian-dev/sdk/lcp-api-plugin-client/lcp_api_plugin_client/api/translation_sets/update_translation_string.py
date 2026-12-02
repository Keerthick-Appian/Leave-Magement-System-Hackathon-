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
    string_uuid: str,
    *,
    body: CreateTranslationStringRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_appian_api_version, Unset):
        headers["X-Appian-Api-Version"] = x_appian_api_version

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/translation-sets/{uuid}/strings/{string_uuid}".format(
            uuid=quote(str(uuid), safe=""),
            string_uuid=quote(str(string_uuid), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | TranslationStringDetail | None:
    if response.status_code == 200:
        response_200 = TranslationStringDetail.from_dict(response.json())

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


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | TranslationStringDetail]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    uuid: str,
    string_uuid: str,
    *,
    client: AuthenticatedClient | Client,
    body: CreateTranslationStringRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | TranslationStringDetail]:
    """Update a translation string

     Replaces all fields of a translation string (replace-all semantics). The key and values map
    (including default locale value) are required.

    Args:
        uuid (str):
        string_uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (CreateTranslationStringRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | TranslationStringDetail]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        string_uuid=string_uuid,
        body=body,
        x_appian_api_version=x_appian_api_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    uuid: str,
    string_uuid: str,
    *,
    client: AuthenticatedClient | Client,
    body: CreateTranslationStringRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | TranslationStringDetail | None:
    """Update a translation string

     Replaces all fields of a translation string (replace-all semantics). The key and values map
    (including default locale value) are required.

    Args:
        uuid (str):
        string_uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (CreateTranslationStringRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | TranslationStringDetail
    """

    return sync_detailed(
        uuid=uuid,
        string_uuid=string_uuid,
        client=client,
        body=body,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    uuid: str,
    string_uuid: str,
    *,
    client: AuthenticatedClient | Client,
    body: CreateTranslationStringRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | TranslationStringDetail]:
    """Update a translation string

     Replaces all fields of a translation string (replace-all semantics). The key and values map
    (including default locale value) are required.

    Args:
        uuid (str):
        string_uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (CreateTranslationStringRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | TranslationStringDetail]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        string_uuid=string_uuid,
        body=body,
        x_appian_api_version=x_appian_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    uuid: str,
    string_uuid: str,
    *,
    client: AuthenticatedClient | Client,
    body: CreateTranslationStringRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | TranslationStringDetail | None:
    """Update a translation string

     Replaces all fields of a translation string (replace-all semantics). The key and values map
    (including default locale value) are required.

    Args:
        uuid (str):
        string_uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (CreateTranslationStringRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | TranslationStringDetail
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            string_uuid=string_uuid,
            client=client,
            body=body,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
