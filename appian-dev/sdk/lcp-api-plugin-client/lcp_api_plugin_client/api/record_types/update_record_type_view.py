from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.record_view import RecordView
from ...models.update_record_view_request import UpdateRecordViewRequest
from ...types import UNSET, Response, Unset


def _get_kwargs(
    uuid: str,
    url_stub: str,
    *,
    body: UpdateRecordViewRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_appian_api_version, Unset):
        headers["X-Appian-Api-Version"] = x_appian_api_version

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/record-types/{uuid}/views/{url_stub}".format(
            uuid=quote(str(uuid), safe=""),
            url_stub=quote(str(url_stub), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | RecordView | None:
    if response.status_code == 200:
        response_200 = RecordView.from_dict(response.json())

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | RecordView]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    uuid: str,
    url_stub: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateRecordViewRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | RecordView]:
    """Update a view on a record type

     Updates an existing view on the specified record type. Only provided fields
    are changed; omitted fields are preserved. The urlStub is immutable.

    visibilityExpr is refused for a view in RULES mode, where it would be stored and never
    evaluated, and securityRule is refused for one in EXPRESSION mode for the same reason.
    Send securityMode alongside to convert: EXPRESSION with visibilityExpr deletes the view's
    Security Rules, RULES with securityRule clears its visibilityExpr — the same either way as
    switching the radio button in the designer and saving.

    The summary view is the exception, in both modes: for urlStub "summary" RULES is refused,
    and so is a visibilityExpr that restricts anyone — only "always visible" ("=true()", the
    designer's "fn!true()", or the expression already stored) is accepted. The designer
    configures no security on that view at all, while the runtime enforces whatever is stored,
    so either kind of restriction there is live and invisible. Converting one to EXPRESSION with
    "=true()" is how a summary view already in RULES mode is repaired.

    Args:
        uuid (str):
        url_stub (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (UpdateRecordViewRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RecordView]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        url_stub=url_stub,
        body=body,
        x_appian_api_version=x_appian_api_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    uuid: str,
    url_stub: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateRecordViewRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | RecordView | None:
    """Update a view on a record type

     Updates an existing view on the specified record type. Only provided fields
    are changed; omitted fields are preserved. The urlStub is immutable.

    visibilityExpr is refused for a view in RULES mode, where it would be stored and never
    evaluated, and securityRule is refused for one in EXPRESSION mode for the same reason.
    Send securityMode alongside to convert: EXPRESSION with visibilityExpr deletes the view's
    Security Rules, RULES with securityRule clears its visibilityExpr — the same either way as
    switching the radio button in the designer and saving.

    The summary view is the exception, in both modes: for urlStub "summary" RULES is refused,
    and so is a visibilityExpr that restricts anyone — only "always visible" ("=true()", the
    designer's "fn!true()", or the expression already stored) is accepted. The designer
    configures no security on that view at all, while the runtime enforces whatever is stored,
    so either kind of restriction there is live and invisible. Converting one to EXPRESSION with
    "=true()" is how a summary view already in RULES mode is repaired.

    Args:
        uuid (str):
        url_stub (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (UpdateRecordViewRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RecordView
    """

    return sync_detailed(
        uuid=uuid,
        url_stub=url_stub,
        client=client,
        body=body,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    uuid: str,
    url_stub: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateRecordViewRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | RecordView]:
    """Update a view on a record type

     Updates an existing view on the specified record type. Only provided fields
    are changed; omitted fields are preserved. The urlStub is immutable.

    visibilityExpr is refused for a view in RULES mode, where it would be stored and never
    evaluated, and securityRule is refused for one in EXPRESSION mode for the same reason.
    Send securityMode alongside to convert: EXPRESSION with visibilityExpr deletes the view's
    Security Rules, RULES with securityRule clears its visibilityExpr — the same either way as
    switching the radio button in the designer and saving.

    The summary view is the exception, in both modes: for urlStub "summary" RULES is refused,
    and so is a visibilityExpr that restricts anyone — only "always visible" ("=true()", the
    designer's "fn!true()", or the expression already stored) is accepted. The designer
    configures no security on that view at all, while the runtime enforces whatever is stored,
    so either kind of restriction there is live and invisible. Converting one to EXPRESSION with
    "=true()" is how a summary view already in RULES mode is repaired.

    Args:
        uuid (str):
        url_stub (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (UpdateRecordViewRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RecordView]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        url_stub=url_stub,
        body=body,
        x_appian_api_version=x_appian_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    uuid: str,
    url_stub: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateRecordViewRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | RecordView | None:
    """Update a view on a record type

     Updates an existing view on the specified record type. Only provided fields
    are changed; omitted fields are preserved. The urlStub is immutable.

    visibilityExpr is refused for a view in RULES mode, where it would be stored and never
    evaluated, and securityRule is refused for one in EXPRESSION mode for the same reason.
    Send securityMode alongside to convert: EXPRESSION with visibilityExpr deletes the view's
    Security Rules, RULES with securityRule clears its visibilityExpr — the same either way as
    switching the radio button in the designer and saving.

    The summary view is the exception, in both modes: for urlStub "summary" RULES is refused,
    and so is a visibilityExpr that restricts anyone — only "always visible" ("=true()", the
    designer's "fn!true()", or the expression already stored) is accepted. The designer
    configures no security on that view at all, while the runtime enforces whatever is stored,
    so either kind of restriction there is live and invisible. Converting one to EXPRESSION with
    "=true()" is how a summary view already in RULES mode is repaired.

    Args:
        uuid (str):
        url_stub (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (UpdateRecordViewRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RecordView
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            url_stub=url_stub,
            client=client,
            body=body,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
