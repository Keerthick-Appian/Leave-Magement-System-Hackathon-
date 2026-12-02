from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.change_record_type_source_request import ChangeRecordTypeSourceRequest
from ...models.change_record_type_source_response import ChangeRecordTypeSourceResponse
from ...models.error import Error
from ...types import UNSET, Response, Unset


def _get_kwargs(
    uuid: str,
    *,
    body: ChangeRecordTypeSourceRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_appian_api_version, Unset):
        headers["X-Appian-Api-Version"] = x_appian_api_version

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/record-types/{uuid}/source".format(
            uuid=quote(str(uuid), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ChangeRecordTypeSourceResponse | Error | None:
    if response.status_code == 200:
        response_200 = ChangeRecordTypeSourceResponse.from_dict(response.json())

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

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ChangeRecordTypeSourceResponse | Error]:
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
    body: ChangeRecordTypeSourceRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[ChangeRecordTypeSourceResponse | Error]:
    """Repoint a record type at a different database table

     Moves a database-backed record type onto another table or view, reconciling every field with the new
    table's columns and reporting what it did.

    **A source change never drops a field.** If any source-mapped field has no column in the target, the
    request is refused with a 400 naming each one and its current column. To move a record type to a
    table that lacks some of its fields, delete those fields first with `DELETE /record-
    types/{uuid}/fields/{fieldUuid}` — which also drops their columns from the table the record type
    reads today — or give each one a column of the target with a `fieldMappings` entry.

    **A record field name never has to equal its column name.** Each field keeps its own name and points
    at a column through `sourceFieldName`; `fieldMappings` is how you set that mapping explicitly. Left
    to itself, each field is matched to a target column by, in order: an explicit `fieldMappings` entry,
    the column it reads today, then the column whose derived field name equals the field's name.

    Custom (expression-backed) fields are not source-mapped and carry over untouched.

    **A column of the target that no field reads does not become a field.** It is reported under
    `columnsIgnored`; name it in `fieldMappings` to map it, or set `addNewColumnsAsFields: true` to take
    every one of them. The record id column is the exception, added either way. This is the same rule
    `POST /record-types` applies to an existing table, and for the same reason: a record type's fields
    are rarely one per column of its table.

    The target is named with `dataSourceName` and `tableName`, both of which come from the discovery
    endpoints: `GET /data-sources` and `GET /data-sources/tables`. `dataSourceName` may be omitted to
    move within the data source the record type already reads.

    Send `dryRun: true` first: it produces the same report — and every refusal — without writing
    anything, which is how a caller discovers what it must change before committing.

    **Implementation**: Backed by RecordTypeHandler.changeRecordTypeSource(). Changing the source
    changes the replica configuration, so Appian schedules a full replica reload on commit; data is not
    immediately queryable.

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (ChangeRecordTypeSourceRequest): The table to move a database-backed record type
            onto, and how to reconcile its fields with that table's columns.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ChangeRecordTypeSourceResponse | Error]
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
    body: ChangeRecordTypeSourceRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> ChangeRecordTypeSourceResponse | Error | None:
    """Repoint a record type at a different database table

     Moves a database-backed record type onto another table or view, reconciling every field with the new
    table's columns and reporting what it did.

    **A source change never drops a field.** If any source-mapped field has no column in the target, the
    request is refused with a 400 naming each one and its current column. To move a record type to a
    table that lacks some of its fields, delete those fields first with `DELETE /record-
    types/{uuid}/fields/{fieldUuid}` — which also drops their columns from the table the record type
    reads today — or give each one a column of the target with a `fieldMappings` entry.

    **A record field name never has to equal its column name.** Each field keeps its own name and points
    at a column through `sourceFieldName`; `fieldMappings` is how you set that mapping explicitly. Left
    to itself, each field is matched to a target column by, in order: an explicit `fieldMappings` entry,
    the column it reads today, then the column whose derived field name equals the field's name.

    Custom (expression-backed) fields are not source-mapped and carry over untouched.

    **A column of the target that no field reads does not become a field.** It is reported under
    `columnsIgnored`; name it in `fieldMappings` to map it, or set `addNewColumnsAsFields: true` to take
    every one of them. The record id column is the exception, added either way. This is the same rule
    `POST /record-types` applies to an existing table, and for the same reason: a record type's fields
    are rarely one per column of its table.

    The target is named with `dataSourceName` and `tableName`, both of which come from the discovery
    endpoints: `GET /data-sources` and `GET /data-sources/tables`. `dataSourceName` may be omitted to
    move within the data source the record type already reads.

    Send `dryRun: true` first: it produces the same report — and every refusal — without writing
    anything, which is how a caller discovers what it must change before committing.

    **Implementation**: Backed by RecordTypeHandler.changeRecordTypeSource(). Changing the source
    changes the replica configuration, so Appian schedules a full replica reload on commit; data is not
    immediately queryable.

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (ChangeRecordTypeSourceRequest): The table to move a database-backed record type
            onto, and how to reconcile its fields with that table's columns.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ChangeRecordTypeSourceResponse | Error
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
    body: ChangeRecordTypeSourceRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[ChangeRecordTypeSourceResponse | Error]:
    """Repoint a record type at a different database table

     Moves a database-backed record type onto another table or view, reconciling every field with the new
    table's columns and reporting what it did.

    **A source change never drops a field.** If any source-mapped field has no column in the target, the
    request is refused with a 400 naming each one and its current column. To move a record type to a
    table that lacks some of its fields, delete those fields first with `DELETE /record-
    types/{uuid}/fields/{fieldUuid}` — which also drops their columns from the table the record type
    reads today — or give each one a column of the target with a `fieldMappings` entry.

    **A record field name never has to equal its column name.** Each field keeps its own name and points
    at a column through `sourceFieldName`; `fieldMappings` is how you set that mapping explicitly. Left
    to itself, each field is matched to a target column by, in order: an explicit `fieldMappings` entry,
    the column it reads today, then the column whose derived field name equals the field's name.

    Custom (expression-backed) fields are not source-mapped and carry over untouched.

    **A column of the target that no field reads does not become a field.** It is reported under
    `columnsIgnored`; name it in `fieldMappings` to map it, or set `addNewColumnsAsFields: true` to take
    every one of them. The record id column is the exception, added either way. This is the same rule
    `POST /record-types` applies to an existing table, and for the same reason: a record type's fields
    are rarely one per column of its table.

    The target is named with `dataSourceName` and `tableName`, both of which come from the discovery
    endpoints: `GET /data-sources` and `GET /data-sources/tables`. `dataSourceName` may be omitted to
    move within the data source the record type already reads.

    Send `dryRun: true` first: it produces the same report — and every refusal — without writing
    anything, which is how a caller discovers what it must change before committing.

    **Implementation**: Backed by RecordTypeHandler.changeRecordTypeSource(). Changing the source
    changes the replica configuration, so Appian schedules a full replica reload on commit; data is not
    immediately queryable.

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (ChangeRecordTypeSourceRequest): The table to move a database-backed record type
            onto, and how to reconcile its fields with that table's columns.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ChangeRecordTypeSourceResponse | Error]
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
    body: ChangeRecordTypeSourceRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> ChangeRecordTypeSourceResponse | Error | None:
    """Repoint a record type at a different database table

     Moves a database-backed record type onto another table or view, reconciling every field with the new
    table's columns and reporting what it did.

    **A source change never drops a field.** If any source-mapped field has no column in the target, the
    request is refused with a 400 naming each one and its current column. To move a record type to a
    table that lacks some of its fields, delete those fields first with `DELETE /record-
    types/{uuid}/fields/{fieldUuid}` — which also drops their columns from the table the record type
    reads today — or give each one a column of the target with a `fieldMappings` entry.

    **A record field name never has to equal its column name.** Each field keeps its own name and points
    at a column through `sourceFieldName`; `fieldMappings` is how you set that mapping explicitly. Left
    to itself, each field is matched to a target column by, in order: an explicit `fieldMappings` entry,
    the column it reads today, then the column whose derived field name equals the field's name.

    Custom (expression-backed) fields are not source-mapped and carry over untouched.

    **A column of the target that no field reads does not become a field.** It is reported under
    `columnsIgnored`; name it in `fieldMappings` to map it, or set `addNewColumnsAsFields: true` to take
    every one of them. The record id column is the exception, added either way. This is the same rule
    `POST /record-types` applies to an existing table, and for the same reason: a record type's fields
    are rarely one per column of its table.

    The target is named with `dataSourceName` and `tableName`, both of which come from the discovery
    endpoints: `GET /data-sources` and `GET /data-sources/tables`. `dataSourceName` may be omitted to
    move within the data source the record type already reads.

    Send `dryRun: true` first: it produces the same report — and every refusal — without writing
    anything, which is how a caller discovers what it must change before committing.

    **Implementation**: Backed by RecordTypeHandler.changeRecordTypeSource(). Changing the source
    changes the replica configuration, so Appian schedules a full replica reload on commit; data is not
    immediately queryable.

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (ChangeRecordTypeSourceRequest): The table to move a database-backed record type
            onto, and how to reconcile its fields with that table's columns.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ChangeRecordTypeSourceResponse | Error
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            client=client,
            body=body,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
