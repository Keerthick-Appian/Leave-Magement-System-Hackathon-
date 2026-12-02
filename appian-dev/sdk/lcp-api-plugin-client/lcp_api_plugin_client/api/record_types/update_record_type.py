from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.record_type import RecordType
from ...models.update_record_type_request import UpdateRecordTypeRequest
from ...types import UNSET, Response, Unset


def _get_kwargs(
    uuid: str,
    *,
    body: UpdateRecordTypeRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_appian_api_version, Unset):
        headers["X-Appian-Api-Version"] = x_appian_api_version

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/record-types/{uuid}".format(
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
    body: UpdateRecordTypeRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | RecordType]:
    """Update an existing record type

     Updates an Appian record type's name, description, plural name, security, title expression, and view
    visibility.
    Fields are applied individually — only the keys present in the request body are modified.
    `securityRules` is the exception and is a full replacement. At least one field must be provided for
    update.

    **View visibility**: `hideNewsView` and `hideRelatedActionsView` toggle those tabs on the record
    type. `hideRecordHeader` applies to the record type's first configured record view and returns 400
    if no record views exist.

    **Field Types**: TEXT, NUMBER, INTEGER, DECIMAL, DATE, DATETIME, BOOLEAN, USER, GROUP, DOCUMENT,
    FOLDER, EXTRA_LONG_TEXT

    **Source Types**: DATABASE, WEB_SERVICE, PROCESS, SALESFORCE, SNOWFLAKE

    **Relationship Types**: ONE_TO_MANY, MANY_TO_ONE, ONE_TO_ONE

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (UpdateRecordTypeRequest): Request body for updating an existing record type (at
            least one field required)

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
    body: UpdateRecordTypeRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | RecordType | None:
    """Update an existing record type

     Updates an Appian record type's name, description, plural name, security, title expression, and view
    visibility.
    Fields are applied individually — only the keys present in the request body are modified.
    `securityRules` is the exception and is a full replacement. At least one field must be provided for
    update.

    **View visibility**: `hideNewsView` and `hideRelatedActionsView` toggle those tabs on the record
    type. `hideRecordHeader` applies to the record type's first configured record view and returns 400
    if no record views exist.

    **Field Types**: TEXT, NUMBER, INTEGER, DECIMAL, DATE, DATETIME, BOOLEAN, USER, GROUP, DOCUMENT,
    FOLDER, EXTRA_LONG_TEXT

    **Source Types**: DATABASE, WEB_SERVICE, PROCESS, SALESFORCE, SNOWFLAKE

    **Relationship Types**: ONE_TO_MANY, MANY_TO_ONE, ONE_TO_ONE

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (UpdateRecordTypeRequest): Request body for updating an existing record type (at
            least one field required)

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
    body: UpdateRecordTypeRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | RecordType]:
    """Update an existing record type

     Updates an Appian record type's name, description, plural name, security, title expression, and view
    visibility.
    Fields are applied individually — only the keys present in the request body are modified.
    `securityRules` is the exception and is a full replacement. At least one field must be provided for
    update.

    **View visibility**: `hideNewsView` and `hideRelatedActionsView` toggle those tabs on the record
    type. `hideRecordHeader` applies to the record type's first configured record view and returns 400
    if no record views exist.

    **Field Types**: TEXT, NUMBER, INTEGER, DECIMAL, DATE, DATETIME, BOOLEAN, USER, GROUP, DOCUMENT,
    FOLDER, EXTRA_LONG_TEXT

    **Source Types**: DATABASE, WEB_SERVICE, PROCESS, SALESFORCE, SNOWFLAKE

    **Relationship Types**: ONE_TO_MANY, MANY_TO_ONE, ONE_TO_ONE

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (UpdateRecordTypeRequest): Request body for updating an existing record type (at
            least one field required)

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
    body: UpdateRecordTypeRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | RecordType | None:
    """Update an existing record type

     Updates an Appian record type's name, description, plural name, security, title expression, and view
    visibility.
    Fields are applied individually — only the keys present in the request body are modified.
    `securityRules` is the exception and is a full replacement. At least one field must be provided for
    update.

    **View visibility**: `hideNewsView` and `hideRelatedActionsView` toggle those tabs on the record
    type. `hideRecordHeader` applies to the record type's first configured record view and returns 400
    if no record views exist.

    **Field Types**: TEXT, NUMBER, INTEGER, DECIMAL, DATE, DATETIME, BOOLEAN, USER, GROUP, DOCUMENT,
    FOLDER, EXTRA_LONG_TEXT

    **Source Types**: DATABASE, WEB_SERVICE, PROCESS, SALESFORCE, SNOWFLAKE

    **Relationship Types**: ONE_TO_MANY, MANY_TO_ONE, ONE_TO_ONE

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (UpdateRecordTypeRequest): Request body for updating an existing record type (at
            least one field required)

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
