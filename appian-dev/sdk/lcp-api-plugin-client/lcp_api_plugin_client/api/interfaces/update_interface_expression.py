from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.interface_expression import InterfaceExpression
from ...models.update_interface_expression_request import UpdateInterfaceExpressionRequest
from ...types import UNSET, Response, Unset


def _get_kwargs(
    uuid: str,
    *,
    body: UpdateInterfaceExpressionRequest,
    validate: bool | Unset = True,
    x_appian_api_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_appian_api_version, Unset):
        headers["X-Appian-Api-Version"] = x_appian_api_version

    params: dict[str, Any] = {}

    params["validate"] = validate

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/interfaces/{uuid}/expression".format(
            uuid=quote(str(uuid), safe=""),
        ),
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | InterfaceExpression | None:
    if response.status_code == 200:
        response_200 = InterfaceExpression.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())

        return response_401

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
) -> Response[Error | InterfaceExpression]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    uuid: str,
    *,
    client: AuthenticatedClient,
    body: UpdateInterfaceExpressionRequest,
    validate: bool | Unset = True,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | InterfaceExpression]:
    """Replace an interface's SAIL expression

     Replaces only the SAIL expression of an interface, leaving name, description and inputs untouched.

    **Implementation**: Backed by InterfaceHandler.updateInterfaceExpression()

    **Validation bypass**: By default the expression is validated exactly as it is by `PUT
    /interfaces/{uuid}` (parse + discovery + strict interface-mode eval). Pass `?validate=false` to
    persist the expression as-is without validating it, which allows storing work-in-progress or
    intentionally incomplete SAIL. This matches the behavior of the in-webapp LCP API endpoint `PUT
    /design-objects/interfaces/{appianId}/expression`, which never validates. An unvalidated expression
    can render a broken interface at runtime, so callers should only bypass validation deliberately.

    **Behavior**:
    - Returns 403 if the interface does not exist or is not an interface
    - Returns 400 if the `expression` key is absent, or if `validate` is not `true`/`false`
    - Returns 409 if `versionId` is supplied and is stale
    - Returns 400 with per-field details when validation is enabled and fails
    - A JSON `null` or empty string clears the expression
    - Creates a new content version and preserves existing test cases

    Args:
        uuid (str):
        validate (bool | Unset):  Default: True.
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (UpdateInterfaceExpressionRequest): Request body for replacing an interface's SAIL
            expression. Only the expression is modified; name, description and inputs are left
            unchanged.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | InterfaceExpression]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        body=body,
        validate=validate,
        x_appian_api_version=x_appian_api_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    uuid: str,
    *,
    client: AuthenticatedClient,
    body: UpdateInterfaceExpressionRequest,
    validate: bool | Unset = True,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | InterfaceExpression | None:
    """Replace an interface's SAIL expression

     Replaces only the SAIL expression of an interface, leaving name, description and inputs untouched.

    **Implementation**: Backed by InterfaceHandler.updateInterfaceExpression()

    **Validation bypass**: By default the expression is validated exactly as it is by `PUT
    /interfaces/{uuid}` (parse + discovery + strict interface-mode eval). Pass `?validate=false` to
    persist the expression as-is without validating it, which allows storing work-in-progress or
    intentionally incomplete SAIL. This matches the behavior of the in-webapp LCP API endpoint `PUT
    /design-objects/interfaces/{appianId}/expression`, which never validates. An unvalidated expression
    can render a broken interface at runtime, so callers should only bypass validation deliberately.

    **Behavior**:
    - Returns 403 if the interface does not exist or is not an interface
    - Returns 400 if the `expression` key is absent, or if `validate` is not `true`/`false`
    - Returns 409 if `versionId` is supplied and is stale
    - Returns 400 with per-field details when validation is enabled and fails
    - A JSON `null` or empty string clears the expression
    - Creates a new content version and preserves existing test cases

    Args:
        uuid (str):
        validate (bool | Unset):  Default: True.
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (UpdateInterfaceExpressionRequest): Request body for replacing an interface's SAIL
            expression. Only the expression is modified; name, description and inputs are left
            unchanged.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | InterfaceExpression
    """

    return sync_detailed(
        uuid=uuid,
        client=client,
        body=body,
        validate=validate,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    uuid: str,
    *,
    client: AuthenticatedClient,
    body: UpdateInterfaceExpressionRequest,
    validate: bool | Unset = True,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | InterfaceExpression]:
    """Replace an interface's SAIL expression

     Replaces only the SAIL expression of an interface, leaving name, description and inputs untouched.

    **Implementation**: Backed by InterfaceHandler.updateInterfaceExpression()

    **Validation bypass**: By default the expression is validated exactly as it is by `PUT
    /interfaces/{uuid}` (parse + discovery + strict interface-mode eval). Pass `?validate=false` to
    persist the expression as-is without validating it, which allows storing work-in-progress or
    intentionally incomplete SAIL. This matches the behavior of the in-webapp LCP API endpoint `PUT
    /design-objects/interfaces/{appianId}/expression`, which never validates. An unvalidated expression
    can render a broken interface at runtime, so callers should only bypass validation deliberately.

    **Behavior**:
    - Returns 403 if the interface does not exist or is not an interface
    - Returns 400 if the `expression` key is absent, or if `validate` is not `true`/`false`
    - Returns 409 if `versionId` is supplied and is stale
    - Returns 400 with per-field details when validation is enabled and fails
    - A JSON `null` or empty string clears the expression
    - Creates a new content version and preserves existing test cases

    Args:
        uuid (str):
        validate (bool | Unset):  Default: True.
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (UpdateInterfaceExpressionRequest): Request body for replacing an interface's SAIL
            expression. Only the expression is modified; name, description and inputs are left
            unchanged.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | InterfaceExpression]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        body=body,
        validate=validate,
        x_appian_api_version=x_appian_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    uuid: str,
    *,
    client: AuthenticatedClient,
    body: UpdateInterfaceExpressionRequest,
    validate: bool | Unset = True,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | InterfaceExpression | None:
    """Replace an interface's SAIL expression

     Replaces only the SAIL expression of an interface, leaving name, description and inputs untouched.

    **Implementation**: Backed by InterfaceHandler.updateInterfaceExpression()

    **Validation bypass**: By default the expression is validated exactly as it is by `PUT
    /interfaces/{uuid}` (parse + discovery + strict interface-mode eval). Pass `?validate=false` to
    persist the expression as-is without validating it, which allows storing work-in-progress or
    intentionally incomplete SAIL. This matches the behavior of the in-webapp LCP API endpoint `PUT
    /design-objects/interfaces/{appianId}/expression`, which never validates. An unvalidated expression
    can render a broken interface at runtime, so callers should only bypass validation deliberately.

    **Behavior**:
    - Returns 403 if the interface does not exist or is not an interface
    - Returns 400 if the `expression` key is absent, or if `validate` is not `true`/`false`
    - Returns 409 if `versionId` is supplied and is stale
    - Returns 400 with per-field details when validation is enabled and fails
    - A JSON `null` or empty string clears the expression
    - Creates a new content version and preserves existing test cases

    Args:
        uuid (str):
        validate (bool | Unset):  Default: True.
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (UpdateInterfaceExpressionRequest): Request body for replacing an interface's SAIL
            expression. Only the expression is modified; name, description and inputs are left
            unchanged.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | InterfaceExpression
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            client=client,
            body=body,
            validate=validate,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
