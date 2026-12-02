from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.application_metadata import ApplicationMetadata
from ...models.error import Error
from ...models.update_application_request import UpdateApplicationRequest
from ...types import UNSET, Response, Unset


def _get_kwargs(
    app_uuid: str,
    *,
    body: UpdateApplicationRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_appian_api_version, Unset):
        headers["X-Appian-Api-Version"] = x_appian_api_version

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/applications/{app_uuid}".format(
            app_uuid=quote(str(app_uuid), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApplicationMetadata | Error | None:
    if response.status_code == 200:
        response_200 = ApplicationMetadata.from_dict(response.json())

        return response_200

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
) -> Response[ApplicationMetadata | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    app_uuid: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateApplicationRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[ApplicationMetadata | Error]:
    """Update application metadata

     Updates the metadata of an existing Appian application: its `name`, `description` and
    `prefix`. Supports partial updates — only the fields present in the request body are
    changed, and a body with none of them is a 400 rather than a no-op.

    **The application's contents are untouched.** This writes only the application's
    metadata section, so the set of objects associated with the application, its
    navigation items and its actions are all left exactly as they were. That is a property
    of *how* this saves, not of what the request happened to omit — the write is scoped to
    the metadata section, and the alternative single-section save would write the
    associated-objects list back from the bean and answer 200 having emptied the
    application.

    Answers with the same body `/objects/batch` returns for an `APPLICATION` item, so a
    caller can compare a write's answer against a read's field for field.

    **Implementation**: Backed by ApplicationHandler.updateApplication()

    Args:
        app_uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (UpdateApplicationRequest): Request body for updating an existing application's
            metadata. At least one field must be present. Nothing here can change what the application
            contains; `urlIdentifier` is read-only and is rejected as the only field in a body.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApplicationMetadata | Error]
    """

    kwargs = _get_kwargs(
        app_uuid=app_uuid,
        body=body,
        x_appian_api_version=x_appian_api_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    app_uuid: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateApplicationRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> ApplicationMetadata | Error | None:
    """Update application metadata

     Updates the metadata of an existing Appian application: its `name`, `description` and
    `prefix`. Supports partial updates — only the fields present in the request body are
    changed, and a body with none of them is a 400 rather than a no-op.

    **The application's contents are untouched.** This writes only the application's
    metadata section, so the set of objects associated with the application, its
    navigation items and its actions are all left exactly as they were. That is a property
    of *how* this saves, not of what the request happened to omit — the write is scoped to
    the metadata section, and the alternative single-section save would write the
    associated-objects list back from the bean and answer 200 having emptied the
    application.

    Answers with the same body `/objects/batch` returns for an `APPLICATION` item, so a
    caller can compare a write's answer against a read's field for field.

    **Implementation**: Backed by ApplicationHandler.updateApplication()

    Args:
        app_uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (UpdateApplicationRequest): Request body for updating an existing application's
            metadata. At least one field must be present. Nothing here can change what the application
            contains; `urlIdentifier` is read-only and is rejected as the only field in a body.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApplicationMetadata | Error
    """

    return sync_detailed(
        app_uuid=app_uuid,
        client=client,
        body=body,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    app_uuid: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateApplicationRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[ApplicationMetadata | Error]:
    """Update application metadata

     Updates the metadata of an existing Appian application: its `name`, `description` and
    `prefix`. Supports partial updates — only the fields present in the request body are
    changed, and a body with none of them is a 400 rather than a no-op.

    **The application's contents are untouched.** This writes only the application's
    metadata section, so the set of objects associated with the application, its
    navigation items and its actions are all left exactly as they were. That is a property
    of *how* this saves, not of what the request happened to omit — the write is scoped to
    the metadata section, and the alternative single-section save would write the
    associated-objects list back from the bean and answer 200 having emptied the
    application.

    Answers with the same body `/objects/batch` returns for an `APPLICATION` item, so a
    caller can compare a write's answer against a read's field for field.

    **Implementation**: Backed by ApplicationHandler.updateApplication()

    Args:
        app_uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (UpdateApplicationRequest): Request body for updating an existing application's
            metadata. At least one field must be present. Nothing here can change what the application
            contains; `urlIdentifier` is read-only and is rejected as the only field in a body.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApplicationMetadata | Error]
    """

    kwargs = _get_kwargs(
        app_uuid=app_uuid,
        body=body,
        x_appian_api_version=x_appian_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    app_uuid: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateApplicationRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> ApplicationMetadata | Error | None:
    """Update application metadata

     Updates the metadata of an existing Appian application: its `name`, `description` and
    `prefix`. Supports partial updates — only the fields present in the request body are
    changed, and a body with none of them is a 400 rather than a no-op.

    **The application's contents are untouched.** This writes only the application's
    metadata section, so the set of objects associated with the application, its
    navigation items and its actions are all left exactly as they were. That is a property
    of *how* this saves, not of what the request happened to omit — the write is scoped to
    the metadata section, and the alternative single-section save would write the
    associated-objects list back from the bean and answer 200 having emptied the
    application.

    Answers with the same body `/objects/batch` returns for an `APPLICATION` item, so a
    caller can compare a write's answer against a read's field for field.

    **Implementation**: Backed by ApplicationHandler.updateApplication()

    Args:
        app_uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (UpdateApplicationRequest): Request body for updating an existing application's
            metadata. At least one field must be present. Nothing here can change what the application
            contains; `urlIdentifier` is read-only and is rejected as the only field in a body.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApplicationMetadata | Error
    """

    return (
        await asyncio_detailed(
            app_uuid=app_uuid,
            client=client,
            body=body,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
