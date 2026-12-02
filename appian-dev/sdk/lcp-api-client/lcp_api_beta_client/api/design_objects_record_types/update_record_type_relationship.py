from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.record_type_relationship import RecordTypeRelationship
from ...types import Response


def _get_kwargs(
    uuid: str,
    relationship_uuid: str,
    *,
    body: RecordTypeRelationship,
    x_appian_api_version: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["X-Appian-Api-Version"] = x_appian_api_version

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/design-objects/record-types/{uuid}/relationships/{relationship_uuid}".format(
            uuid=quote(str(uuid), safe=""),
            relationship_uuid=quote(str(relationship_uuid), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | RecordTypeRelationship | None:
    if response.status_code == 200:
        response_200 = RecordTypeRelationship.from_dict(response.json())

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

    if response.status_code == 404:
        response_404 = ErrorResponse.from_dict(response.json())

        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ErrorResponse | RecordTypeRelationship]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    uuid: str,
    relationship_uuid: str,
    *,
    client: AuthenticatedClient,
    body: RecordTypeRelationship,
    x_appian_api_version: str,
) -> Response[ErrorResponse | RecordTypeRelationship]:
    """Update a record type relationship

    Args:
        uuid (str):
        relationship_uuid (str):
        x_appian_api_version (str):  Example: 2026-01-08.
        body (RecordTypeRelationship):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | RecordTypeRelationship]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        relationship_uuid=relationship_uuid,
        body=body,
        x_appian_api_version=x_appian_api_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    uuid: str,
    relationship_uuid: str,
    *,
    client: AuthenticatedClient,
    body: RecordTypeRelationship,
    x_appian_api_version: str,
) -> ErrorResponse | RecordTypeRelationship | None:
    """Update a record type relationship

    Args:
        uuid (str):
        relationship_uuid (str):
        x_appian_api_version (str):  Example: 2026-01-08.
        body (RecordTypeRelationship):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | RecordTypeRelationship
    """

    return sync_detailed(
        uuid=uuid,
        relationship_uuid=relationship_uuid,
        client=client,
        body=body,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    uuid: str,
    relationship_uuid: str,
    *,
    client: AuthenticatedClient,
    body: RecordTypeRelationship,
    x_appian_api_version: str,
) -> Response[ErrorResponse | RecordTypeRelationship]:
    """Update a record type relationship

    Args:
        uuid (str):
        relationship_uuid (str):
        x_appian_api_version (str):  Example: 2026-01-08.
        body (RecordTypeRelationship):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | RecordTypeRelationship]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        relationship_uuid=relationship_uuid,
        body=body,
        x_appian_api_version=x_appian_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    uuid: str,
    relationship_uuid: str,
    *,
    client: AuthenticatedClient,
    body: RecordTypeRelationship,
    x_appian_api_version: str,
) -> ErrorResponse | RecordTypeRelationship | None:
    """Update a record type relationship

    Args:
        uuid (str):
        relationship_uuid (str):
        x_appian_api_version (str):  Example: 2026-01-08.
        body (RecordTypeRelationship):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | RecordTypeRelationship
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            relationship_uuid=relationship_uuid,
            client=client,
            body=body,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
