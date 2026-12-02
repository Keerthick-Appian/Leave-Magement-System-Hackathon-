from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.test_rule_request import TestRuleRequest
from ...models.test_rule_response import TestRuleResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    uuid: str,
    *,
    body: TestRuleRequest | Unset = UNSET,
    x_appian_api_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_appian_api_version, Unset):
        headers["X-Appian-Api-Version"] = x_appian_api_version

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/interfaces/{uuid}/test".format(
            uuid=quote(str(uuid), safe=""),
        ),
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | TestRuleResponse | None:
    if response.status_code == 200:
        response_200 = TestRuleResponse.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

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
) -> Response[Error | TestRuleResponse]:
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
    body: TestRuleRequest | Unset = UNSET,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | TestRuleResponse]:
    """Test an interface

     Evaluates an interface with the provided inputs and returns the result. Use diagnostics.error to
    check for runtime rendering failures.

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (TestRuleRequest | Unset): Request body for testing a rule-type design object
            (expression rule, integration, or decision).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | TestRuleResponse]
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
    body: TestRuleRequest | Unset = UNSET,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | TestRuleResponse | None:
    """Test an interface

     Evaluates an interface with the provided inputs and returns the result. Use diagnostics.error to
    check for runtime rendering failures.

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (TestRuleRequest | Unset): Request body for testing a rule-type design object
            (expression rule, integration, or decision).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | TestRuleResponse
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
    body: TestRuleRequest | Unset = UNSET,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | TestRuleResponse]:
    """Test an interface

     Evaluates an interface with the provided inputs and returns the result. Use diagnostics.error to
    check for runtime rendering failures.

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (TestRuleRequest | Unset): Request body for testing a rule-type design object
            (expression rule, integration, or decision).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | TestRuleResponse]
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
    body: TestRuleRequest | Unset = UNSET,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | TestRuleResponse | None:
    """Test an interface

     Evaluates an interface with the provided inputs and returns the result. Use diagnostics.error to
    check for runtime rendering failures.

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (TestRuleRequest | Unset): Request body for testing a rule-type design object
            (expression rule, integration, or decision).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | TestRuleResponse
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            client=client,
            body=body,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
