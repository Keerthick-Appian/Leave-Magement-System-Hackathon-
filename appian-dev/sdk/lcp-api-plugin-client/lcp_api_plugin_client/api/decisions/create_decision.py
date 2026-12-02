from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.create_decision_request import CreateDecisionRequest
from ...models.decision import Decision
from ...models.error import Error
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: CreateDecisionRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_appian_api_version, Unset):
        headers["X-Appian-Api-Version"] = x_appian_api_version

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/decisions",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Decision | Error | None:
    if response.status_code == 201:
        response_201 = Decision.from_dict(response.json())

        return response_201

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Decision | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CreateDecisionRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Decision | Error]:
    """Create a decision

     Creates a decision from a generated table expression, as appian-dev's merge does for a decision a
    branch drafted from an existing one. The expression is the decision designer's output and is
    required: this API cannot generate a table, so a decision is first made in the designer and its
    expression, inputs, hit policy and metadata are copied from a read of it. **Implementation**: Backed
    by DecisionHandler.createDecision() **Behavior**: - The `versionKey` inside the expression is re-
    minted, as every designer save does. - `parentFolderUuid` or `appUuid` places the decision;
    `appUuid` also adds it to the application. - The name is checked as the designer checks a rule name.
    - An omitted `hitPolicy` leaves the decision with none; it is not set to UNIQUE.

    Args:
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (CreateDecisionRequest): Request body for creating a decision.

            Either `parentFolderUuid` or `appUuid` must be provided, as for an expression rule.

            `expression` is required here where an expression rule's is optional, and that difference
            is deliberate. A rule with no definition is an empty rule a designer then writes; a
            decision with no definition is an object the decision designer cannot open, and this API
            cannot generate the text — only the designer can. So a blank one is refused, naming the
            designer, rather than accepted into a state nothing can recover from.

            The practical path to a new decision is therefore: create it in the decision designer,
            read it, and write it back — or copy an existing decision's `expression` and edit the
            rows.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Decision | Error]
    """

    kwargs = _get_kwargs(
        body=body,
        x_appian_api_version=x_appian_api_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: CreateDecisionRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Decision | Error | None:
    """Create a decision

     Creates a decision from a generated table expression, as appian-dev's merge does for a decision a
    branch drafted from an existing one. The expression is the decision designer's output and is
    required: this API cannot generate a table, so a decision is first made in the designer and its
    expression, inputs, hit policy and metadata are copied from a read of it. **Implementation**: Backed
    by DecisionHandler.createDecision() **Behavior**: - The `versionKey` inside the expression is re-
    minted, as every designer save does. - `parentFolderUuid` or `appUuid` places the decision;
    `appUuid` also adds it to the application. - The name is checked as the designer checks a rule name.
    - An omitted `hitPolicy` leaves the decision with none; it is not set to UNIQUE.

    Args:
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (CreateDecisionRequest): Request body for creating a decision.

            Either `parentFolderUuid` or `appUuid` must be provided, as for an expression rule.

            `expression` is required here where an expression rule's is optional, and that difference
            is deliberate. A rule with no definition is an empty rule a designer then writes; a
            decision with no definition is an object the decision designer cannot open, and this API
            cannot generate the text — only the designer can. So a blank one is refused, naming the
            designer, rather than accepted into a state nothing can recover from.

            The practical path to a new decision is therefore: create it in the decision designer,
            read it, and write it back — or copy an existing decision's `expression` and edit the
            rows.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Decision | Error
    """

    return sync_detailed(
        client=client,
        body=body,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CreateDecisionRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Decision | Error]:
    """Create a decision

     Creates a decision from a generated table expression, as appian-dev's merge does for a decision a
    branch drafted from an existing one. The expression is the decision designer's output and is
    required: this API cannot generate a table, so a decision is first made in the designer and its
    expression, inputs, hit policy and metadata are copied from a read of it. **Implementation**: Backed
    by DecisionHandler.createDecision() **Behavior**: - The `versionKey` inside the expression is re-
    minted, as every designer save does. - `parentFolderUuid` or `appUuid` places the decision;
    `appUuid` also adds it to the application. - The name is checked as the designer checks a rule name.
    - An omitted `hitPolicy` leaves the decision with none; it is not set to UNIQUE.

    Args:
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (CreateDecisionRequest): Request body for creating a decision.

            Either `parentFolderUuid` or `appUuid` must be provided, as for an expression rule.

            `expression` is required here where an expression rule's is optional, and that difference
            is deliberate. A rule with no definition is an empty rule a designer then writes; a
            decision with no definition is an object the decision designer cannot open, and this API
            cannot generate the text — only the designer can. So a blank one is refused, naming the
            designer, rather than accepted into a state nothing can recover from.

            The practical path to a new decision is therefore: create it in the decision designer,
            read it, and write it back — or copy an existing decision's `expression` and edit the
            rows.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Decision | Error]
    """

    kwargs = _get_kwargs(
        body=body,
        x_appian_api_version=x_appian_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: CreateDecisionRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Decision | Error | None:
    """Create a decision

     Creates a decision from a generated table expression, as appian-dev's merge does for a decision a
    branch drafted from an existing one. The expression is the decision designer's output and is
    required: this API cannot generate a table, so a decision is first made in the designer and its
    expression, inputs, hit policy and metadata are copied from a read of it. **Implementation**: Backed
    by DecisionHandler.createDecision() **Behavior**: - The `versionKey` inside the expression is re-
    minted, as every designer save does. - `parentFolderUuid` or `appUuid` places the decision;
    `appUuid` also adds it to the application. - The name is checked as the designer checks a rule name.
    - An omitted `hitPolicy` leaves the decision with none; it is not set to UNIQUE.

    Args:
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (CreateDecisionRequest): Request body for creating a decision.

            Either `parentFolderUuid` or `appUuid` must be provided, as for an expression rule.

            `expression` is required here where an expression rule's is optional, and that difference
            is deliberate. A rule with no definition is an empty rule a designer then writes; a
            decision with no definition is an object the decision designer cannot open, and this API
            cannot generate the text — only the designer can. So a blank one is refused, naming the
            designer, rather than accepted into a state nothing can recover from.

            The practical path to a new decision is therefore: create it in the decision designer,
            read it, and write it back — or copy an existing decision's `expression` and edit the
            rows.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Decision | Error
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
