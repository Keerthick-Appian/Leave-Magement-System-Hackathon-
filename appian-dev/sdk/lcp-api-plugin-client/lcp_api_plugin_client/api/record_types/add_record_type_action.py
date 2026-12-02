from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.create_record_action_request import CreateRecordActionRequest
from ...models.error import Error
from ...models.record_action import RecordAction
from ...types import UNSET, Response, Unset


def _get_kwargs(
    uuid: str,
    *,
    body: CreateRecordActionRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_appian_api_version, Unset):
        headers["X-Appian-Api-Version"] = x_appian_api_version

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/record-types/{uuid}/actions".format(
            uuid=quote(str(uuid), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | RecordAction | None:
    if response.status_code == 201:
        response_201 = RecordAction.from_dict(response.json())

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
    *,
    client: AuthenticatedClient | Client,
    body: CreateRecordActionRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | RecordAction]:
    """Add a record action to a record type

     Adds a new record action to the specified record type. The action triggers
    a process model from either the record list or record view context.

    **Validation**: displayName, processModelUuid, actionType, and key are required.
    The actionType must be either "LIST_ACTION" or "RELATED_ACTION". The processModelUuid
    must resolve to a valid process model. contextExpr is only valid for RELATED_ACTION.

    **Security**: an action is created in Security Expression mode (securityMode
    EXPRESSION), governed by visibilityExpr, unless the request names the other mode. Send
    securityMode RULES together with a securityRule to create it in Security Rules mode
    instead — the same pair as on update, and the pair is required: RULES without a rule
    admits nobody, and a securityRule without RULES would be stored where nothing reads it.
    Both are refused. A list action's rule cannot have row conditions (see securityRule).

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (CreateRecordActionRequest): A record action that triggers a process model from a
            record list or record view

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RecordAction]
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
    body: CreateRecordActionRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | RecordAction | None:
    """Add a record action to a record type

     Adds a new record action to the specified record type. The action triggers
    a process model from either the record list or record view context.

    **Validation**: displayName, processModelUuid, actionType, and key are required.
    The actionType must be either "LIST_ACTION" or "RELATED_ACTION". The processModelUuid
    must resolve to a valid process model. contextExpr is only valid for RELATED_ACTION.

    **Security**: an action is created in Security Expression mode (securityMode
    EXPRESSION), governed by visibilityExpr, unless the request names the other mode. Send
    securityMode RULES together with a securityRule to create it in Security Rules mode
    instead — the same pair as on update, and the pair is required: RULES without a rule
    admits nobody, and a securityRule without RULES would be stored where nothing reads it.
    Both are refused. A list action's rule cannot have row conditions (see securityRule).

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (CreateRecordActionRequest): A record action that triggers a process model from a
            record list or record view

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RecordAction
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
    body: CreateRecordActionRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | RecordAction]:
    """Add a record action to a record type

     Adds a new record action to the specified record type. The action triggers
    a process model from either the record list or record view context.

    **Validation**: displayName, processModelUuid, actionType, and key are required.
    The actionType must be either "LIST_ACTION" or "RELATED_ACTION". The processModelUuid
    must resolve to a valid process model. contextExpr is only valid for RELATED_ACTION.

    **Security**: an action is created in Security Expression mode (securityMode
    EXPRESSION), governed by visibilityExpr, unless the request names the other mode. Send
    securityMode RULES together with a securityRule to create it in Security Rules mode
    instead — the same pair as on update, and the pair is required: RULES without a rule
    admits nobody, and a securityRule without RULES would be stored where nothing reads it.
    Both are refused. A list action's rule cannot have row conditions (see securityRule).

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (CreateRecordActionRequest): A record action that triggers a process model from a
            record list or record view

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RecordAction]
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
    body: CreateRecordActionRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | RecordAction | None:
    """Add a record action to a record type

     Adds a new record action to the specified record type. The action triggers
    a process model from either the record list or record view context.

    **Validation**: displayName, processModelUuid, actionType, and key are required.
    The actionType must be either "LIST_ACTION" or "RELATED_ACTION". The processModelUuid
    must resolve to a valid process model. contextExpr is only valid for RELATED_ACTION.

    **Security**: an action is created in Security Expression mode (securityMode
    EXPRESSION), governed by visibilityExpr, unless the request names the other mode. Send
    securityMode RULES together with a securityRule to create it in Security Rules mode
    instead — the same pair as on update, and the pair is required: RULES without a rule
    admits nobody, and a securityRule without RULES would be stored where nothing reads it.
    Both are refused. A list action's rule cannot have row conditions (see securityRule).

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (CreateRecordActionRequest): A record action that triggers a process model from a
            record list or record view

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RecordAction
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            client=client,
            body=body,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
