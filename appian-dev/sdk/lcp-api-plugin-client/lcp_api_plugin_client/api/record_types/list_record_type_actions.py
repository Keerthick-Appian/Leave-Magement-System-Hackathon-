from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.record_action import RecordAction
from ...types import UNSET, Response, Unset


def _get_kwargs(
    uuid: str,
    *,
    x_appian_api_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_appian_api_version, Unset):
        headers["X-Appian-Api-Version"] = x_appian_api_version

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/record-types/{uuid}/actions".format(
            uuid=quote(str(uuid), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | list[RecordAction] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = RecordAction.from_dict(response_200_item_data)

            response_200.append(response_200_item)

        return response_200

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())

        return response_403

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | list[RecordAction]]:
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
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | list[RecordAction]]:
    """List record actions for a record type

     Retrieves all record actions configured on the specified record type.
    Actions are returned as a combined list: LIST_ACTION actions first, then RELATED_ACTION
    actions. Each action triggers a process model from the specified context.

    Read securityMode before acting on visibilityExpr: under RULES the action is governed
    by guided Security Rules and its visibilityExpr is not evaluated. Such an action
    reports its rule in securityRule, which can be edited and PUT back.

    Read titleSource before displaying displayName, for the same reason: displayName is one
    stored column, and only titleSource says whether it holds the label, a SAIL expression
    the platform evaluates, or a value that is not shown because the label comes from the
    process model's name.

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | list[RecordAction]]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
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
    x_appian_api_version: str | Unset = UNSET,
) -> Error | list[RecordAction] | None:
    """List record actions for a record type

     Retrieves all record actions configured on the specified record type.
    Actions are returned as a combined list: LIST_ACTION actions first, then RELATED_ACTION
    actions. Each action triggers a process model from the specified context.

    Read securityMode before acting on visibilityExpr: under RULES the action is governed
    by guided Security Rules and its visibilityExpr is not evaluated. Such an action
    reports its rule in securityRule, which can be edited and PUT back.

    Read titleSource before displaying displayName, for the same reason: displayName is one
    stored column, and only titleSource says whether it holds the label, a SAIL expression
    the platform evaluates, or a value that is not shown because the label comes from the
    process model's name.

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | list[RecordAction]
    """

    return sync_detailed(
        uuid=uuid,
        client=client,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    uuid: str,
    *,
    client: AuthenticatedClient | Client,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | list[RecordAction]]:
    """List record actions for a record type

     Retrieves all record actions configured on the specified record type.
    Actions are returned as a combined list: LIST_ACTION actions first, then RELATED_ACTION
    actions. Each action triggers a process model from the specified context.

    Read securityMode before acting on visibilityExpr: under RULES the action is governed
    by guided Security Rules and its visibilityExpr is not evaluated. Such an action
    reports its rule in securityRule, which can be edited and PUT back.

    Read titleSource before displaying displayName, for the same reason: displayName is one
    stored column, and only titleSource says whether it holds the label, a SAIL expression
    the platform evaluates, or a value that is not shown because the label comes from the
    process model's name.

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | list[RecordAction]]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        x_appian_api_version=x_appian_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    uuid: str,
    *,
    client: AuthenticatedClient | Client,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | list[RecordAction] | None:
    """List record actions for a record type

     Retrieves all record actions configured on the specified record type.
    Actions are returned as a combined list: LIST_ACTION actions first, then RELATED_ACTION
    actions. Each action triggers a process model from the specified context.

    Read securityMode before acting on visibilityExpr: under RULES the action is governed
    by guided Security Rules and its visibilityExpr is not evaluated. Such an action
    reports its rule in securityRule, which can be edited and PUT back.

    Read titleSource before displaying displayName, for the same reason: displayName is one
    stored column, and only titleSource says whether it holds the label, a SAIL expression
    the platform evaluates, or a value that is not shown because the label comes from the
    process model's name.

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | list[RecordAction]
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            client=client,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
