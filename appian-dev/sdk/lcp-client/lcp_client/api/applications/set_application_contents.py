from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.application_content_list import ApplicationContentList
from ...models.application_content_reference_write import ApplicationContentReferenceWrite
from ...models.error_response import ErrorResponse
from ...types import Response


def _get_kwargs(
    application_id: str,
    *,
    body: list[ApplicationContentReferenceWrite],
    x_appian_api_version: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["X-Appian-Api-Version"] = x_appian_api_version

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/applications/{application_id}/contents".format(
            application_id=quote(str(application_id), safe=""),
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
) -> ApplicationContentList | ErrorResponse | None:
    if response.status_code == 200:
        response_200 = ApplicationContentList.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = ErrorResponse.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = ErrorResponse.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = ErrorResponse.from_dict(response.json())

        return response_403

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ApplicationContentList | ErrorResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    application_id: str,
    *,
    client: AuthenticatedClient,
    body: list[ApplicationContentReferenceWrite],
    x_appian_api_version: str,
) -> Response[ApplicationContentList | ErrorResponse]:
    """Set application contents

     Replaces the complete set of objects belonging to this application.
    Objects in the request body are added; objects currently in the application
    but absent from the request body are removed. This is a full-replacement
    operation (not additive).

    Args:
        application_id (str):
        x_appian_api_version (str):  Example: 2026-01-08.
        body (list[ApplicationContentReferenceWrite]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApplicationContentList | ErrorResponse]
    """

    kwargs = _get_kwargs(
        application_id=application_id,
        body=body,
        x_appian_api_version=x_appian_api_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    application_id: str,
    *,
    client: AuthenticatedClient,
    body: list[ApplicationContentReferenceWrite],
    x_appian_api_version: str,
) -> ApplicationContentList | ErrorResponse | None:
    """Set application contents

     Replaces the complete set of objects belonging to this application.
    Objects in the request body are added; objects currently in the application
    but absent from the request body are removed. This is a full-replacement
    operation (not additive).

    Args:
        application_id (str):
        x_appian_api_version (str):  Example: 2026-01-08.
        body (list[ApplicationContentReferenceWrite]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApplicationContentList | ErrorResponse
    """

    return sync_detailed(
        application_id=application_id,
        client=client,
        body=body,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    application_id: str,
    *,
    client: AuthenticatedClient,
    body: list[ApplicationContentReferenceWrite],
    x_appian_api_version: str,
) -> Response[ApplicationContentList | ErrorResponse]:
    """Set application contents

     Replaces the complete set of objects belonging to this application.
    Objects in the request body are added; objects currently in the application
    but absent from the request body are removed. This is a full-replacement
    operation (not additive).

    Args:
        application_id (str):
        x_appian_api_version (str):  Example: 2026-01-08.
        body (list[ApplicationContentReferenceWrite]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApplicationContentList | ErrorResponse]
    """

    kwargs = _get_kwargs(
        application_id=application_id,
        body=body,
        x_appian_api_version=x_appian_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    application_id: str,
    *,
    client: AuthenticatedClient,
    body: list[ApplicationContentReferenceWrite],
    x_appian_api_version: str,
) -> ApplicationContentList | ErrorResponse | None:
    """Set application contents

     Replaces the complete set of objects belonging to this application.
    Objects in the request body are added; objects currently in the application
    but absent from the request body are removed. This is a full-replacement
    operation (not additive).

    Args:
        application_id (str):
        x_appian_api_version (str):  Example: 2026-01-08.
        body (list[ApplicationContentReferenceWrite]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApplicationContentList | ErrorResponse
    """

    return (
        await asyncio_detailed(
            application_id=application_id,
            client=client,
            body=body,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
