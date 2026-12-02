from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.decision import Decision
from ...models.error import Error
from ...models.update_decision_request import UpdateDecisionRequest
from ...types import UNSET, Response, Unset


def _get_kwargs(
    uuid: str,
    *,
    body: UpdateDecisionRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_appian_api_version, Unset):
        headers["X-Appian-Api-Version"] = x_appian_api_version

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/decisions/{uuid}".format(
            uuid=quote(str(uuid), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Decision | Error | None:
    if response.status_code == 200:
        response_200 = Decision.from_dict(response.json())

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Decision | Error]:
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
    body: UpdateDecisionRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Decision | Error]:
    """Update a decision

     Updates a decision. Only the fields provided are modified; at least one is required. **The table**:
    `expression`, `inputs`, `hitPolicy`, `inputMetadata` and `outputMetadata` are written as given. The
    decision designer generates them together, so a body taken from a read of the same decision is
    consistent and a value edited inside it stays consistent; restructuring the table (adding an input
    or a column) has to be done in the designer. The `versionKey` inside the expression is re-minted on
    every write that carries one. **Implementation**: Backed by DecisionHandler.updateDecision()
    **Behavior**: - `versionId` gives optimistic concurrency; a stale one is a 409 before anything is
    written. - A new `name` is checked the way the decision designer checks a rule name: it cannot be
    all digits, cannot contain spaces or special characters, and cannot be used by another rule or a
    built-in function. An unchanged name is not rechecked. - Test values saved for the decision in the
    designer are carried over to the new version. - `description` is cleared with `""`; `null` is
    refused. - A value the platform refuses is a 400 carrying the platform's message. A designer's edit
    lock is a 409 and nothing is written.

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (UpdateDecisionRequest): Request body for updating a decision. At least one field is
            required, and an omitted field keeps its current value.

            `expression` may be omitted but not blanked: an empty definition is not an empty decision,
            it is a decision with no table, so `""` is refused and an update that means to leave the
            table alone simply omits the key. When it is present, its `versionKey` is re-minted.

            Each metadata list is replaced whole rather than merged, because an entry has no address
            of its own — `inputId` pairs it with an input and means nothing outside the list. Omitting
            a list leaves the stored one alone; sending `[]` clears it.

            A new `name` is checked the way the designer checks a rule name (not all digits, no spaces
            or special characters, not used by another rule or function) and a bad one is a 400 naming
            the problem. Test values saved for the decision in the designer are carried to the new
            version.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Decision | Error]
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
    body: UpdateDecisionRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Decision | Error | None:
    """Update a decision

     Updates a decision. Only the fields provided are modified; at least one is required. **The table**:
    `expression`, `inputs`, `hitPolicy`, `inputMetadata` and `outputMetadata` are written as given. The
    decision designer generates them together, so a body taken from a read of the same decision is
    consistent and a value edited inside it stays consistent; restructuring the table (adding an input
    or a column) has to be done in the designer. The `versionKey` inside the expression is re-minted on
    every write that carries one. **Implementation**: Backed by DecisionHandler.updateDecision()
    **Behavior**: - `versionId` gives optimistic concurrency; a stale one is a 409 before anything is
    written. - A new `name` is checked the way the decision designer checks a rule name: it cannot be
    all digits, cannot contain spaces or special characters, and cannot be used by another rule or a
    built-in function. An unchanged name is not rechecked. - Test values saved for the decision in the
    designer are carried over to the new version. - `description` is cleared with `""`; `null` is
    refused. - A value the platform refuses is a 400 carrying the platform's message. A designer's edit
    lock is a 409 and nothing is written.

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (UpdateDecisionRequest): Request body for updating a decision. At least one field is
            required, and an omitted field keeps its current value.

            `expression` may be omitted but not blanked: an empty definition is not an empty decision,
            it is a decision with no table, so `""` is refused and an update that means to leave the
            table alone simply omits the key. When it is present, its `versionKey` is re-minted.

            Each metadata list is replaced whole rather than merged, because an entry has no address
            of its own — `inputId` pairs it with an input and means nothing outside the list. Omitting
            a list leaves the stored one alone; sending `[]` clears it.

            A new `name` is checked the way the designer checks a rule name (not all digits, no spaces
            or special characters, not used by another rule or function) and a bad one is a 400 naming
            the problem. Test values saved for the decision in the designer are carried to the new
            version.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Decision | Error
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
    body: UpdateDecisionRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Decision | Error]:
    """Update a decision

     Updates a decision. Only the fields provided are modified; at least one is required. **The table**:
    `expression`, `inputs`, `hitPolicy`, `inputMetadata` and `outputMetadata` are written as given. The
    decision designer generates them together, so a body taken from a read of the same decision is
    consistent and a value edited inside it stays consistent; restructuring the table (adding an input
    or a column) has to be done in the designer. The `versionKey` inside the expression is re-minted on
    every write that carries one. **Implementation**: Backed by DecisionHandler.updateDecision()
    **Behavior**: - `versionId` gives optimistic concurrency; a stale one is a 409 before anything is
    written. - A new `name` is checked the way the decision designer checks a rule name: it cannot be
    all digits, cannot contain spaces or special characters, and cannot be used by another rule or a
    built-in function. An unchanged name is not rechecked. - Test values saved for the decision in the
    designer are carried over to the new version. - `description` is cleared with `""`; `null` is
    refused. - A value the platform refuses is a 400 carrying the platform's message. A designer's edit
    lock is a 409 and nothing is written.

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (UpdateDecisionRequest): Request body for updating a decision. At least one field is
            required, and an omitted field keeps its current value.

            `expression` may be omitted but not blanked: an empty definition is not an empty decision,
            it is a decision with no table, so `""` is refused and an update that means to leave the
            table alone simply omits the key. When it is present, its `versionKey` is re-minted.

            Each metadata list is replaced whole rather than merged, because an entry has no address
            of its own — `inputId` pairs it with an input and means nothing outside the list. Omitting
            a list leaves the stored one alone; sending `[]` clears it.

            A new `name` is checked the way the designer checks a rule name (not all digits, no spaces
            or special characters, not used by another rule or function) and a bad one is a 400 naming
            the problem. Test values saved for the decision in the designer are carried to the new
            version.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Decision | Error]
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
    body: UpdateDecisionRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Decision | Error | None:
    """Update a decision

     Updates a decision. Only the fields provided are modified; at least one is required. **The table**:
    `expression`, `inputs`, `hitPolicy`, `inputMetadata` and `outputMetadata` are written as given. The
    decision designer generates them together, so a body taken from a read of the same decision is
    consistent and a value edited inside it stays consistent; restructuring the table (adding an input
    or a column) has to be done in the designer. The `versionKey` inside the expression is re-minted on
    every write that carries one. **Implementation**: Backed by DecisionHandler.updateDecision()
    **Behavior**: - `versionId` gives optimistic concurrency; a stale one is a 409 before anything is
    written. - A new `name` is checked the way the decision designer checks a rule name: it cannot be
    all digits, cannot contain spaces or special characters, and cannot be used by another rule or a
    built-in function. An unchanged name is not rechecked. - Test values saved for the decision in the
    designer are carried over to the new version. - `description` is cleared with `""`; `null` is
    refused. - A value the platform refuses is a 400 carrying the platform's message. A designer's edit
    lock is a 409 and nothing is written.

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (UpdateDecisionRequest): Request body for updating a decision. At least one field is
            required, and an omitted field keeps its current value.

            `expression` may be omitted but not blanked: an empty definition is not an empty decision,
            it is a decision with no table, so `""` is refused and an update that means to leave the
            table alone simply omits the key. When it is present, its `versionKey` is re-minted.

            Each metadata list is replaced whole rather than merged, because an entry has no address
            of its own — `inputId` pairs it with an input and means nothing outside the list. Omitting
            a list leaves the stored one alone; sending `[]` clears it.

            A new `name` is checked the way the designer checks a rule name (not all digits, no spaces
            or special characters, not used by another rule or function) and a bad one is a 400 naming
            the problem. Test values saved for the decision in the designer are carried to the new
            version.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Decision | Error
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            client=client,
            body=body,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
