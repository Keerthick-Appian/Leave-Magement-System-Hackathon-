from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.add_record_type_relationship_request import AddRecordTypeRelationshipRequest
from ...models.error import Error
from ...models.record_type import RecordType
from ...types import UNSET, Response, Unset


def _get_kwargs(
    uuid: str,
    *,
    body: AddRecordTypeRelationshipRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_appian_api_version, Unset):
        headers["X-Appian-Api-Version"] = x_appian_api_version

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/record-types/{uuid}/relationships".format(
            uuid=quote(str(uuid), safe=""),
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
    *,
    client: AuthenticatedClient | Client,
    body: AddRecordTypeRelationshipRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | RecordType]:
    """Add a relationship to a record type

     Adds a new relationship to an existing Appian record type without modifying other
    configurations. This endpoint provides a focused way to create relationships between
    record types by specifying the source and target fields and relationship type.

    **Implementation**: Backed by RecordTypeHandler.addRecordTypeRelationship()

    **Relationship Types**: ONE_TO_MANY, MANY_TO_ONE, ONE_TO_ONE

    **Validation**: The endpoint validates that both record types exist, that the specified
    fields exist in their respective record types, and that the relationship type is valid.

    **updateBehavior**: optional. Left out, the relationship gets the record type designer's
    default for it, so it behaves as one created in the designer: a ONE_TO_ONE from this record
    type's identifier to a non-identifier field cascades, as does a ONE_TO_MANY, unless a view or
    a custom field is involved (see AddRecordTypeRelationshipRequest). Sent, it is stored only if
    the record type designer could give the relationship
    that value, and refused with 400 otherwise (see AddRecordTypeRelationshipRequest).

    **Response**: Returns the complete updated record type with all fields and relationships,
    including the newly created relationship with its generated UUID.

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (AddRecordTypeRelationshipRequest): Request body for adding a relationship to a
            record type

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RecordType]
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
    body: AddRecordTypeRelationshipRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | RecordType | None:
    """Add a relationship to a record type

     Adds a new relationship to an existing Appian record type without modifying other
    configurations. This endpoint provides a focused way to create relationships between
    record types by specifying the source and target fields and relationship type.

    **Implementation**: Backed by RecordTypeHandler.addRecordTypeRelationship()

    **Relationship Types**: ONE_TO_MANY, MANY_TO_ONE, ONE_TO_ONE

    **Validation**: The endpoint validates that both record types exist, that the specified
    fields exist in their respective record types, and that the relationship type is valid.

    **updateBehavior**: optional. Left out, the relationship gets the record type designer's
    default for it, so it behaves as one created in the designer: a ONE_TO_ONE from this record
    type's identifier to a non-identifier field cascades, as does a ONE_TO_MANY, unless a view or
    a custom field is involved (see AddRecordTypeRelationshipRequest). Sent, it is stored only if
    the record type designer could give the relationship
    that value, and refused with 400 otherwise (see AddRecordTypeRelationshipRequest).

    **Response**: Returns the complete updated record type with all fields and relationships,
    including the newly created relationship with its generated UUID.

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (AddRecordTypeRelationshipRequest): Request body for adding a relationship to a
            record type

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RecordType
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
    body: AddRecordTypeRelationshipRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | RecordType]:
    """Add a relationship to a record type

     Adds a new relationship to an existing Appian record type without modifying other
    configurations. This endpoint provides a focused way to create relationships between
    record types by specifying the source and target fields and relationship type.

    **Implementation**: Backed by RecordTypeHandler.addRecordTypeRelationship()

    **Relationship Types**: ONE_TO_MANY, MANY_TO_ONE, ONE_TO_ONE

    **Validation**: The endpoint validates that both record types exist, that the specified
    fields exist in their respective record types, and that the relationship type is valid.

    **updateBehavior**: optional. Left out, the relationship gets the record type designer's
    default for it, so it behaves as one created in the designer: a ONE_TO_ONE from this record
    type's identifier to a non-identifier field cascades, as does a ONE_TO_MANY, unless a view or
    a custom field is involved (see AddRecordTypeRelationshipRequest). Sent, it is stored only if
    the record type designer could give the relationship
    that value, and refused with 400 otherwise (see AddRecordTypeRelationshipRequest).

    **Response**: Returns the complete updated record type with all fields and relationships,
    including the newly created relationship with its generated UUID.

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (AddRecordTypeRelationshipRequest): Request body for adding a relationship to a
            record type

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RecordType]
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
    body: AddRecordTypeRelationshipRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | RecordType | None:
    """Add a relationship to a record type

     Adds a new relationship to an existing Appian record type without modifying other
    configurations. This endpoint provides a focused way to create relationships between
    record types by specifying the source and target fields and relationship type.

    **Implementation**: Backed by RecordTypeHandler.addRecordTypeRelationship()

    **Relationship Types**: ONE_TO_MANY, MANY_TO_ONE, ONE_TO_ONE

    **Validation**: The endpoint validates that both record types exist, that the specified
    fields exist in their respective record types, and that the relationship type is valid.

    **updateBehavior**: optional. Left out, the relationship gets the record type designer's
    default for it, so it behaves as one created in the designer: a ONE_TO_ONE from this record
    type's identifier to a non-identifier field cascades, as does a ONE_TO_MANY, unless a view or
    a custom field is involved (see AddRecordTypeRelationshipRequest). Sent, it is stored only if
    the record type designer could give the relationship
    that value, and refused with 400 otherwise (see AddRecordTypeRelationshipRequest).

    **Response**: Returns the complete updated record type with all fields and relationships,
    including the newly created relationship with its generated UUID.

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (AddRecordTypeRelationshipRequest): Request body for adding a relationship to a
            record type

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RecordType
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            client=client,
            body=body,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
