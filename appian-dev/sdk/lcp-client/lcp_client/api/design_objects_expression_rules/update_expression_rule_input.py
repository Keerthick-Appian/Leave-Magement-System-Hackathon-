from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.rule_input_definition import RuleInputDefinition
from ...types import Response


def _get_kwargs(
    appian_id: str,
    input_name: str,
    *,
    body: RuleInputDefinition,
    x_appian_api_version: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["X-Appian-Api-Version"] = x_appian_api_version

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/design-objects/expression-rules/{appian_id}/inputs/{input_name}".format(
            appian_id=quote(str(appian_id), safe=""),
            input_name=quote(str(input_name), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | RuleInputDefinition | None:
    if response.status_code == 200:
        response_200 = RuleInputDefinition.from_dict(response.json())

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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ErrorResponse | RuleInputDefinition]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    appian_id: str,
    input_name: str,
    *,
    client: AuthenticatedClient,
    body: RuleInputDefinition,
    x_appian_api_version: str,
) -> Response[ErrorResponse | RuleInputDefinition]:
    """Update an input of an expression rule

    Args:
        appian_id (str):
        input_name (str):
        x_appian_api_version (str):  Example: 2026-01-08.
        body (RuleInputDefinition): Standard rule input definition used across design objects.
            Defines an input parameter with name, type, and optional description.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | RuleInputDefinition]
    """

    kwargs = _get_kwargs(
        appian_id=appian_id,
        input_name=input_name,
        body=body,
        x_appian_api_version=x_appian_api_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    appian_id: str,
    input_name: str,
    *,
    client: AuthenticatedClient,
    body: RuleInputDefinition,
    x_appian_api_version: str,
) -> ErrorResponse | RuleInputDefinition | None:
    """Update an input of an expression rule

    Args:
        appian_id (str):
        input_name (str):
        x_appian_api_version (str):  Example: 2026-01-08.
        body (RuleInputDefinition): Standard rule input definition used across design objects.
            Defines an input parameter with name, type, and optional description.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | RuleInputDefinition
    """

    return sync_detailed(
        appian_id=appian_id,
        input_name=input_name,
        client=client,
        body=body,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    appian_id: str,
    input_name: str,
    *,
    client: AuthenticatedClient,
    body: RuleInputDefinition,
    x_appian_api_version: str,
) -> Response[ErrorResponse | RuleInputDefinition]:
    """Update an input of an expression rule

    Args:
        appian_id (str):
        input_name (str):
        x_appian_api_version (str):  Example: 2026-01-08.
        body (RuleInputDefinition): Standard rule input definition used across design objects.
            Defines an input parameter with name, type, and optional description.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | RuleInputDefinition]
    """

    kwargs = _get_kwargs(
        appian_id=appian_id,
        input_name=input_name,
        body=body,
        x_appian_api_version=x_appian_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    appian_id: str,
    input_name: str,
    *,
    client: AuthenticatedClient,
    body: RuleInputDefinition,
    x_appian_api_version: str,
) -> ErrorResponse | RuleInputDefinition | None:
    """Update an input of an expression rule

    Args:
        appian_id (str):
        input_name (str):
        x_appian_api_version (str):  Example: 2026-01-08.
        body (RuleInputDefinition): Standard rule input definition used across design objects.
            Defines an input parameter with name, type, and optional description.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | RuleInputDefinition
    """

    return (
        await asyncio_detailed(
            appian_id=appian_id,
            input_name=input_name,
            client=client,
            body=body,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
