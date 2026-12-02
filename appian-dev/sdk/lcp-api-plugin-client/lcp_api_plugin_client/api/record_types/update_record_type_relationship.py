from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.record_type import RecordType
from ...models.update_record_type_relationship_request import UpdateRecordTypeRelationshipRequest
from ...types import UNSET, Response, Unset


def _get_kwargs(
    uuid: str,
    rel_uuid: str,
    *,
    body: UpdateRecordTypeRelationshipRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_appian_api_version, Unset):
        headers["X-Appian-Api-Version"] = x_appian_api_version

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/record-types/{uuid}/relationships/{rel_uuid}".format(
            uuid=quote(str(uuid), safe=""),
            rel_uuid=quote(str(rel_uuid), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | RecordType | None:
    if response.status_code == 200:
        response_200 = RecordType.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | RecordType]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    uuid: str,
    rel_uuid: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateRecordTypeRelationshipRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | RecordType]:
    """Update a relationship on a record type

     Updates an existing relationship on a record type. Only provided fields are changed; omitted fields
    are left unchanged. An updateBehavior is checked against the record type designer's rules (see
    AddRecordTypeRelationshipRequest) and refused with 400 when it would not give the relationship that
    value.

    Args:
        uuid (str):
        rel_uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (UpdateRecordTypeRelationshipRequest): Request body for updating a relationship on a
            record type. Only provided fields are changed.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RecordType]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        rel_uuid=rel_uuid,
        body=body,
        x_appian_api_version=x_appian_api_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    uuid: str,
    rel_uuid: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateRecordTypeRelationshipRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | RecordType | None:
    """Update a relationship on a record type

     Updates an existing relationship on a record type. Only provided fields are changed; omitted fields
    are left unchanged. An updateBehavior is checked against the record type designer's rules (see
    AddRecordTypeRelationshipRequest) and refused with 400 when it would not give the relationship that
    value.

    Args:
        uuid (str):
        rel_uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (UpdateRecordTypeRelationshipRequest): Request body for updating a relationship on a
            record type. Only provided fields are changed.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RecordType
    """

    return sync_detailed(
        uuid=uuid,
        rel_uuid=rel_uuid,
        client=client,
        body=body,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    uuid: str,
    rel_uuid: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateRecordTypeRelationshipRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | RecordType]:
    """Update a relationship on a record type

     Updates an existing relationship on a record type. Only provided fields are changed; omitted fields
    are left unchanged. An updateBehavior is checked against the record type designer's rules (see
    AddRecordTypeRelationshipRequest) and refused with 400 when it would not give the relationship that
    value.

    Args:
        uuid (str):
        rel_uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (UpdateRecordTypeRelationshipRequest): Request body for updating a relationship on a
            record type. Only provided fields are changed.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RecordType]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        rel_uuid=rel_uuid,
        body=body,
        x_appian_api_version=x_appian_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    uuid: str,
    rel_uuid: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateRecordTypeRelationshipRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | RecordType | None:
    """Update a relationship on a record type

     Updates an existing relationship on a record type. Only provided fields are changed; omitted fields
    are left unchanged. An updateBehavior is checked against the record type designer's rules (see
    AddRecordTypeRelationshipRequest) and refused with 400 when it would not give the relationship that
    value.

    Args:
        uuid (str):
        rel_uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (UpdateRecordTypeRelationshipRequest): Request body for updating a relationship on a
            record type. Only provided fields are changed.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RecordType
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            rel_uuid=rel_uuid,
            client=client,
            body=body,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
