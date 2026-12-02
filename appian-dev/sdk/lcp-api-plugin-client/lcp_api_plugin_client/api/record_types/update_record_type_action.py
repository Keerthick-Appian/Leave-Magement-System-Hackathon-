from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.record_action import RecordAction
from ...models.update_record_action_request import UpdateRecordActionRequest
from ...types import UNSET, Response, Unset


def _get_kwargs(
    uuid: str,
    action_uuid: str,
    *,
    body: UpdateRecordActionRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_appian_api_version, Unset):
        headers["X-Appian-Api-Version"] = x_appian_api_version

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/record-types/{uuid}/actions/{action_uuid}".format(
            uuid=quote(str(uuid), safe=""),
            action_uuid=quote(str(action_uuid), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | RecordAction | None:
    if response.status_code == 200:
        response_200 = RecordAction.from_dict(response.json())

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
) -> Response[Error | RecordAction]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    uuid: str,
    action_uuid: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateRecordActionRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | RecordAction]:
    """Update a record action by UUID

     Updates an existing record action on the specified record type. Uses partial
    update semantics — only fields provided in the request body are changed, omitted
    fields retain their current values. The actionType field is immutable and cannot
    be changed.

    visibilityExpr is refused for an action in RULES mode, where it would be stored and never
    evaluated, and securityRule is refused for one in EXPRESSION mode for the same reason.
    Send securityMode alongside to convert: EXPRESSION with visibilityExpr deletes the action's
    Security Rules, RULES with securityRule clears its visibilityExpr — the same either way as
    switching the radio button in the designer and saving.

    Args:
        uuid (str):
        action_uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (UpdateRecordActionRequest): Partial update for a record action. Only provided fields
            are changed.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RecordAction]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        action_uuid=action_uuid,
        body=body,
        x_appian_api_version=x_appian_api_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    uuid: str,
    action_uuid: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateRecordActionRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | RecordAction | None:
    """Update a record action by UUID

     Updates an existing record action on the specified record type. Uses partial
    update semantics — only fields provided in the request body are changed, omitted
    fields retain their current values. The actionType field is immutable and cannot
    be changed.

    visibilityExpr is refused for an action in RULES mode, where it would be stored and never
    evaluated, and securityRule is refused for one in EXPRESSION mode for the same reason.
    Send securityMode alongside to convert: EXPRESSION with visibilityExpr deletes the action's
    Security Rules, RULES with securityRule clears its visibilityExpr — the same either way as
    switching the radio button in the designer and saving.

    Args:
        uuid (str):
        action_uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (UpdateRecordActionRequest): Partial update for a record action. Only provided fields
            are changed.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RecordAction
    """

    return sync_detailed(
        uuid=uuid,
        action_uuid=action_uuid,
        client=client,
        body=body,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    uuid: str,
    action_uuid: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateRecordActionRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | RecordAction]:
    """Update a record action by UUID

     Updates an existing record action on the specified record type. Uses partial
    update semantics — only fields provided in the request body are changed, omitted
    fields retain their current values. The actionType field is immutable and cannot
    be changed.

    visibilityExpr is refused for an action in RULES mode, where it would be stored and never
    evaluated, and securityRule is refused for one in EXPRESSION mode for the same reason.
    Send securityMode alongside to convert: EXPRESSION with visibilityExpr deletes the action's
    Security Rules, RULES with securityRule clears its visibilityExpr — the same either way as
    switching the radio button in the designer and saving.

    Args:
        uuid (str):
        action_uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (UpdateRecordActionRequest): Partial update for a record action. Only provided fields
            are changed.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RecordAction]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        action_uuid=action_uuid,
        body=body,
        x_appian_api_version=x_appian_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    uuid: str,
    action_uuid: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateRecordActionRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | RecordAction | None:
    """Update a record action by UUID

     Updates an existing record action on the specified record type. Uses partial
    update semantics — only fields provided in the request body are changed, omitted
    fields retain their current values. The actionType field is immutable and cannot
    be changed.

    visibilityExpr is refused for an action in RULES mode, where it would be stored and never
    evaluated, and securityRule is refused for one in EXPRESSION mode for the same reason.
    Send securityMode alongside to convert: EXPRESSION with visibilityExpr deletes the action's
    Security Rules, RULES with securityRule clears its visibilityExpr — the same either way as
    switching the radio button in the designer and saving.

    Args:
        uuid (str):
        action_uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (UpdateRecordActionRequest): Partial update for a record action. Only provided fields
            are changed.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RecordAction
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            action_uuid=action_uuid,
            client=client,
            body=body,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
