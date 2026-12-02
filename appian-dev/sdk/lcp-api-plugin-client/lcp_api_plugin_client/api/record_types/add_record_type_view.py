from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.create_record_view_request import CreateRecordViewRequest
from ...models.error import Error
from ...models.record_view import RecordView
from ...types import UNSET, Response, Unset


def _get_kwargs(
    uuid: str,
    *,
    body: CreateRecordViewRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_appian_api_version, Unset):
        headers["X-Appian-Api-Version"] = x_appian_api_version

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/record-types/{uuid}/views".format(
            uuid=quote(str(uuid), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | RecordView | None:
    if response.status_code == 201:
        response_201 = RecordView.from_dict(response.json())

        return response_201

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | RecordView]:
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
    body: CreateRecordViewRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | RecordView]:
    """Add a view to a record type

     Adds a new view (detail view tab) to the specified record type. The view is
    appended to the end of the tab order. A urlStub is auto-generated and returned
    in the response.

    **Security**: a view is created in Security Expression mode (securityMode EXPRESSION),
    governed by visibilityExpr, unless the request names the other mode. Send securityMode
    RULES together with a securityRule to create it in Security Rules mode instead — the same
    pair as on update, and the pair is required: RULES without a rule admits nobody, and a
    securityRule without RULES would be stored where nothing reads it. Both are refused.

    A record type's first view always becomes its summary view, and the summary view carries
    no security of its own: the designer configures neither a rule nor an expression there,
    while the runtime enforces whatever is stored. So creating a first view in RULES mode is
    refused, and its visibilityExpr may only say "always visible" ("=true()", or the designer's
    "fn!true()"). Restrict the record with the record type's securityRules, or put the
    restricted content in a later view.

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (CreateRecordViewRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RecordView]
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
    body: CreateRecordViewRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | RecordView | None:
    """Add a view to a record type

     Adds a new view (detail view tab) to the specified record type. The view is
    appended to the end of the tab order. A urlStub is auto-generated and returned
    in the response.

    **Security**: a view is created in Security Expression mode (securityMode EXPRESSION),
    governed by visibilityExpr, unless the request names the other mode. Send securityMode
    RULES together with a securityRule to create it in Security Rules mode instead — the same
    pair as on update, and the pair is required: RULES without a rule admits nobody, and a
    securityRule without RULES would be stored where nothing reads it. Both are refused.

    A record type's first view always becomes its summary view, and the summary view carries
    no security of its own: the designer configures neither a rule nor an expression there,
    while the runtime enforces whatever is stored. So creating a first view in RULES mode is
    refused, and its visibilityExpr may only say "always visible" ("=true()", or the designer's
    "fn!true()"). Restrict the record with the record type's securityRules, or put the
    restricted content in a later view.

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (CreateRecordViewRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RecordView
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
    body: CreateRecordViewRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | RecordView]:
    """Add a view to a record type

     Adds a new view (detail view tab) to the specified record type. The view is
    appended to the end of the tab order. A urlStub is auto-generated and returned
    in the response.

    **Security**: a view is created in Security Expression mode (securityMode EXPRESSION),
    governed by visibilityExpr, unless the request names the other mode. Send securityMode
    RULES together with a securityRule to create it in Security Rules mode instead — the same
    pair as on update, and the pair is required: RULES without a rule admits nobody, and a
    securityRule without RULES would be stored where nothing reads it. Both are refused.

    A record type's first view always becomes its summary view, and the summary view carries
    no security of its own: the designer configures neither a rule nor an expression there,
    while the runtime enforces whatever is stored. So creating a first view in RULES mode is
    refused, and its visibilityExpr may only say "always visible" ("=true()", or the designer's
    "fn!true()"). Restrict the record with the record type's securityRules, or put the
    restricted content in a later view.

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (CreateRecordViewRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RecordView]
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
    body: CreateRecordViewRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | RecordView | None:
    """Add a view to a record type

     Adds a new view (detail view tab) to the specified record type. The view is
    appended to the end of the tab order. A urlStub is auto-generated and returned
    in the response.

    **Security**: a view is created in Security Expression mode (securityMode EXPRESSION),
    governed by visibilityExpr, unless the request names the other mode. Send securityMode
    RULES together with a securityRule to create it in Security Rules mode instead — the same
    pair as on update, and the pair is required: RULES without a rule admits nobody, and a
    securityRule without RULES would be stored where nothing reads it. Both are refused.

    A record type's first view always becomes its summary view, and the summary view carries
    no security of its own: the designer configures neither a rule nor an expression there,
    while the runtime enforces whatever is stored. So creating a first view in RULES mode is
    refused, and its visibilityExpr may only say "always visible" ("=true()", or the designer's
    "fn!true()"). Restrict the record with the record type's securityRules, or put the
    restricted content in a later view.

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (CreateRecordViewRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RecordView
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            client=client,
            body=body,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
