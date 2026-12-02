from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.run_agent_test_cases_request import RunAgentTestCasesRequest
from ...models.run_agent_test_cases_response import RunAgentTestCasesResponse
from ...types import Response


def _get_kwargs(
    uuid: UUID,
    *,
    body: RunAgentTestCasesRequest,
    x_appian_api_version: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["X-Appian-Api-Version"] = x_appian_api_version

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/design-objects/agents/{uuid}/run-test-cases".format(
            uuid=quote(str(uuid), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | RunAgentTestCasesResponse | None:
    if response.status_code == 202:
        response_202 = RunAgentTestCasesResponse.from_dict(response.json())

        return response_202

    if response.status_code == 400:
        response_400 = ErrorResponse.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = ErrorResponse.from_dict(response.json())

        return response_401

    if response.status_code == 404:
        response_404 = ErrorResponse.from_dict(response.json())

        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ErrorResponse | RunAgentTestCasesResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    uuid: UUID,
    *,
    client: AuthenticatedClient,
    body: RunAgentTestCasesRequest,
    x_appian_api_version: str,
) -> Response[ErrorResponse | RunAgentTestCasesResponse]:
    """Run test cases

     Start agent runs for each test case. Loops over test cases × runsPerTestCase,
    tagging each run with a shared bulk execution ID. Returns the bulk execution ID and agent run IDs.

    Args:
        uuid (UUID):
        x_appian_api_version (str):  Example: 2026-01-08.
        body (RunAgentTestCasesRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | RunAgentTestCasesResponse]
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
    uuid: UUID,
    *,
    client: AuthenticatedClient,
    body: RunAgentTestCasesRequest,
    x_appian_api_version: str,
) -> ErrorResponse | RunAgentTestCasesResponse | None:
    """Run test cases

     Start agent runs for each test case. Loops over test cases × runsPerTestCase,
    tagging each run with a shared bulk execution ID. Returns the bulk execution ID and agent run IDs.

    Args:
        uuid (UUID):
        x_appian_api_version (str):  Example: 2026-01-08.
        body (RunAgentTestCasesRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | RunAgentTestCasesResponse
    """

    return sync_detailed(
        uuid=uuid,
        client=client,
        body=body,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    uuid: UUID,
    *,
    client: AuthenticatedClient,
    body: RunAgentTestCasesRequest,
    x_appian_api_version: str,
) -> Response[ErrorResponse | RunAgentTestCasesResponse]:
    """Run test cases

     Start agent runs for each test case. Loops over test cases × runsPerTestCase,
    tagging each run with a shared bulk execution ID. Returns the bulk execution ID and agent run IDs.

    Args:
        uuid (UUID):
        x_appian_api_version (str):  Example: 2026-01-08.
        body (RunAgentTestCasesRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | RunAgentTestCasesResponse]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        body=body,
        x_appian_api_version=x_appian_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    uuid: UUID,
    *,
    client: AuthenticatedClient,
    body: RunAgentTestCasesRequest,
    x_appian_api_version: str,
) -> ErrorResponse | RunAgentTestCasesResponse | None:
    """Run test cases

     Start agent runs for each test case. Loops over test cases × runsPerTestCase,
    tagging each run with a shared bulk execution ID. Returns the bulk execution ID and agent run IDs.

    Args:
        uuid (UUID):
        x_appian_api_version (str):  Example: 2026-01-08.
        body (RunAgentTestCasesRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | RunAgentTestCasesResponse
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            client=client,
            body=body,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
