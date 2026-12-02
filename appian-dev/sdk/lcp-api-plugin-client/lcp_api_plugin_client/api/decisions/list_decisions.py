from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.paginated_decision_list import PaginatedDecisionList
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    query: str | Unset = UNSET,
    limit: int | Unset = 50,
    offset: int | Unset = 0,
    x_appian_api_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_appian_api_version, Unset):
        headers["X-Appian-Api-Version"] = x_appian_api_version

    params: dict[str, Any] = {}

    params["query"] = query

    params["limit"] = limit

    params["offset"] = offset

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/decisions",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | PaginatedDecisionList | None:
    if response.status_code == 200:
        response_200 = PaginatedDecisionList.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | PaginatedDecisionList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    query: str | Unset = UNSET,
    limit: int | Unset = 50,
    offset: int | Unset = 0,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | PaginatedDecisionList]:
    """List all decisions

     Retrieves a paginated list of the decision design objects (rule subtype 4) in the system, returning
    a summary of each: uuid, name and description. The expression is never included; use `GET
    /decisions/{uuid}` for it. A decision is not a gateway `decision` on a process-model node, and the
    legacy decision table (rule subtype 2) is not listed. **Implementation**: Backed by
    DecisionHandler.listDecisions() **Search Behavior**: The query is split on whitespace; a decision
    matches when every word appears in its name, or every word appears in its description, ignoring
    case. Results are sorted by name, and `total` is the number of decisions matching the search. For
    application-scoped listing, use `/applications/{appUuid}/decisions`.

    Args:
        query (str | Unset):
        limit (int | Unset):  Default: 50.
        offset (int | Unset):  Default: 0.
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PaginatedDecisionList]
    """

    kwargs = _get_kwargs(
        query=query,
        limit=limit,
        offset=offset,
        x_appian_api_version=x_appian_api_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    query: str | Unset = UNSET,
    limit: int | Unset = 50,
    offset: int | Unset = 0,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | PaginatedDecisionList | None:
    """List all decisions

     Retrieves a paginated list of the decision design objects (rule subtype 4) in the system, returning
    a summary of each: uuid, name and description. The expression is never included; use `GET
    /decisions/{uuid}` for it. A decision is not a gateway `decision` on a process-model node, and the
    legacy decision table (rule subtype 2) is not listed. **Implementation**: Backed by
    DecisionHandler.listDecisions() **Search Behavior**: The query is split on whitespace; a decision
    matches when every word appears in its name, or every word appears in its description, ignoring
    case. Results are sorted by name, and `total` is the number of decisions matching the search. For
    application-scoped listing, use `/applications/{appUuid}/decisions`.

    Args:
        query (str | Unset):
        limit (int | Unset):  Default: 50.
        offset (int | Unset):  Default: 0.
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PaginatedDecisionList
    """

    return sync_detailed(
        client=client,
        query=query,
        limit=limit,
        offset=offset,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    query: str | Unset = UNSET,
    limit: int | Unset = 50,
    offset: int | Unset = 0,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | PaginatedDecisionList]:
    """List all decisions

     Retrieves a paginated list of the decision design objects (rule subtype 4) in the system, returning
    a summary of each: uuid, name and description. The expression is never included; use `GET
    /decisions/{uuid}` for it. A decision is not a gateway `decision` on a process-model node, and the
    legacy decision table (rule subtype 2) is not listed. **Implementation**: Backed by
    DecisionHandler.listDecisions() **Search Behavior**: The query is split on whitespace; a decision
    matches when every word appears in its name, or every word appears in its description, ignoring
    case. Results are sorted by name, and `total` is the number of decisions matching the search. For
    application-scoped listing, use `/applications/{appUuid}/decisions`.

    Args:
        query (str | Unset):
        limit (int | Unset):  Default: 50.
        offset (int | Unset):  Default: 0.
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PaginatedDecisionList]
    """

    kwargs = _get_kwargs(
        query=query,
        limit=limit,
        offset=offset,
        x_appian_api_version=x_appian_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    query: str | Unset = UNSET,
    limit: int | Unset = 50,
    offset: int | Unset = 0,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | PaginatedDecisionList | None:
    """List all decisions

     Retrieves a paginated list of the decision design objects (rule subtype 4) in the system, returning
    a summary of each: uuid, name and description. The expression is never included; use `GET
    /decisions/{uuid}` for it. A decision is not a gateway `decision` on a process-model node, and the
    legacy decision table (rule subtype 2) is not listed. **Implementation**: Backed by
    DecisionHandler.listDecisions() **Search Behavior**: The query is split on whitespace; a decision
    matches when every word appears in its name, or every word appears in its description, ignoring
    case. Results are sorted by name, and `total` is the number of decisions matching the search. For
    application-scoped listing, use `/applications/{appUuid}/decisions`.

    Args:
        query (str | Unset):
        limit (int | Unset):  Default: 50.
        offset (int | Unset):  Default: 0.
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PaginatedDecisionList
    """

    return (
        await asyncio_detailed(
            client=client,
            query=query,
            limit=limit,
            offset=offset,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
