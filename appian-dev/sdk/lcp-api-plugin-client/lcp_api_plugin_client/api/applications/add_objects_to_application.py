from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.add_objects_to_application_request import AddObjectsToApplicationRequest
from ...models.add_objects_to_application_response import AddObjectsToApplicationResponse
from ...models.error import Error
from ...types import UNSET, Response, Unset


def _get_kwargs(
    app_uuid: str,
    *,
    body: AddObjectsToApplicationRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_appian_api_version, Unset):
        headers["X-Appian-Api-Version"] = x_appian_api_version

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/applications/{app_uuid}/objects".format(
            app_uuid=quote(str(app_uuid), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AddObjectsToApplicationResponse | Error | None:
    if response.status_code == 200:
        response_200 = AddObjectsToApplicationResponse.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[AddObjectsToApplicationResponse | Error]:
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
    body: AddObjectsToApplicationRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[AddObjectsToApplicationResponse | Error]:
    """Add design objects to application

     Adds existing design objects to an application by UUID. Each object's type is
    inferred from its UUID, so the caller does not declare it; for a custom data type, pass
    its qualified name as the uuid. Most design object and content types can be added — the
    authoritative set is whatever the server can resolve and associate, so the request
    carries only UUIDs.

    Each UUID is rejected per-object rather than failing the whole batch, in one of two ways.
    A UUID that does not resolve — deleted, mistyped, or a valid object of a type this
    endpoint does not yet handle (such as a feed) — is reported as unresolvable.
    A UUID that resolves to a valid object whose type cannot be added to an application (such
    as an application) is reported as non-addable. The operation is idempotent: adding an
    object that is already a member is not an error.

    Args:
        app_uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (AddObjectsToApplicationRequest): Request body for adding design objects to an
            application.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AddObjectsToApplicationResponse | Error]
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
    body: AddObjectsToApplicationRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> AddObjectsToApplicationResponse | Error | None:
    """Add design objects to application

     Adds existing design objects to an application by UUID. Each object's type is
    inferred from its UUID, so the caller does not declare it; for a custom data type, pass
    its qualified name as the uuid. Most design object and content types can be added — the
    authoritative set is whatever the server can resolve and associate, so the request
    carries only UUIDs.

    Each UUID is rejected per-object rather than failing the whole batch, in one of two ways.
    A UUID that does not resolve — deleted, mistyped, or a valid object of a type this
    endpoint does not yet handle (such as a feed) — is reported as unresolvable.
    A UUID that resolves to a valid object whose type cannot be added to an application (such
    as an application) is reported as non-addable. The operation is idempotent: adding an
    object that is already a member is not an error.

    Args:
        app_uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (AddObjectsToApplicationRequest): Request body for adding design objects to an
            application.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AddObjectsToApplicationResponse | Error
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
    body: AddObjectsToApplicationRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[AddObjectsToApplicationResponse | Error]:
    """Add design objects to application

     Adds existing design objects to an application by UUID. Each object's type is
    inferred from its UUID, so the caller does not declare it; for a custom data type, pass
    its qualified name as the uuid. Most design object and content types can be added — the
    authoritative set is whatever the server can resolve and associate, so the request
    carries only UUIDs.

    Each UUID is rejected per-object rather than failing the whole batch, in one of two ways.
    A UUID that does not resolve — deleted, mistyped, or a valid object of a type this
    endpoint does not yet handle (such as a feed) — is reported as unresolvable.
    A UUID that resolves to a valid object whose type cannot be added to an application (such
    as an application) is reported as non-addable. The operation is idempotent: adding an
    object that is already a member is not an error.

    Args:
        app_uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (AddObjectsToApplicationRequest): Request body for adding design objects to an
            application.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AddObjectsToApplicationResponse | Error]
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
    body: AddObjectsToApplicationRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> AddObjectsToApplicationResponse | Error | None:
    """Add design objects to application

     Adds existing design objects to an application by UUID. Each object's type is
    inferred from its UUID, so the caller does not declare it; for a custom data type, pass
    its qualified name as the uuid. Most design object and content types can be added — the
    authoritative set is whatever the server can resolve and associate, so the request
    carries only UUIDs.

    Each UUID is rejected per-object rather than failing the whole batch, in one of two ways.
    A UUID that does not resolve — deleted, mistyped, or a valid object of a type this
    endpoint does not yet handle (such as a feed) — is reported as unresolvable.
    A UUID that resolves to a valid object whose type cannot be added to an application (such
    as an application) is reported as non-addable. The operation is idempotent: adding an
    object that is already a member is not an error.

    Args:
        app_uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (AddObjectsToApplicationRequest): Request body for adding design objects to an
            application.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AddObjectsToApplicationResponse | Error
    """

    return (
        await asyncio_detailed(
            app_uuid=app_uuid,
            client=client,
            body=body,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
