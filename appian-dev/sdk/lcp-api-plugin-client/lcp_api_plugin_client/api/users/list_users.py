from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.paginated_user_list import PaginatedUserList
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    usernames: str | Unset = UNSET,
    limit: int | Unset = 50,
    offset: int | Unset = 0,
    x_appian_api_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_appian_api_version, Unset):
        headers["X-Appian-Api-Version"] = x_appian_api_version

    params: dict[str, Any] = {}

    params["usernames"] = usernames

    params["limit"] = limit

    params["offset"] = offset

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/users",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | PaginatedUserList | None:
    if response.status_code == 200:
        response_200 = PaginatedUserList.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())

        return response_500

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | PaginatedUserList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    usernames: str | Unset = UNSET,
    limit: int | Unset = 50,
    offset: int | Unset = 0,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | PaginatedUserList]:
    """List users from the site's directory

     Reads the site's user directory. This operation only reads it; `POST /users` creates a user, and
    nothing here updates or deactivates one.

    **Two shapes, chosen by the query string.** With no `usernames`, this returns a page of every user
    on the site, sorted by username ascending and case-insensitively so that a paged read visits each
    user exactly once — a sort that changed between pages would show some users twice and others never.
    With `usernames`, it returns just those users; `limit` and `offset` are ignored, and `missing` names
    the ones the site does not hold.

    **`missing` is why the named form exists.** The underlying SDK call is all-or-nothing: one unknown
    username fails the whole batch. A caller resolving a list of names needs to know *which* name is
    unknown, so this endpoint falls back to reading them individually and reports the answer rather than
    failing. The happy path still costs one engine call.

    **Never returns `socialSecurityNumber`.** The bean exposes it and `user(username,
    "socialSecurityNumber")` reads it, so its absence is a decision of this API rather than a limit of
    the SDK.

    **No text field is ever an empty string.** The bean spells "nothing" as `""` for most properties
    while `user(username, field)` evaluates to `null` for the same ones, so empty is mapped to `null`
    and this response reports what the engine reports. Measured on a live site 2026-09-05:
    `displayName`, `middleName`, `supervisorName`, `city`, `state`, `country`, `zipCode`, `phoneOffice`
    and `customField1` all came back `""` from the bean and `null` from the evaluator, while every non-
    empty value agreed exactly. A value that merely looks like an absence is still a value — `titleName`
    of `"None"` is a real string, and is returned as one.

    Args:
        usernames (str | Unset):
        limit (int | Unset):  Default: 50.
        offset (int | Unset):  Default: 0.
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PaginatedUserList]
    """

    kwargs = _get_kwargs(
        usernames=usernames,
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
    usernames: str | Unset = UNSET,
    limit: int | Unset = 50,
    offset: int | Unset = 0,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | PaginatedUserList | None:
    """List users from the site's directory

     Reads the site's user directory. This operation only reads it; `POST /users` creates a user, and
    nothing here updates or deactivates one.

    **Two shapes, chosen by the query string.** With no `usernames`, this returns a page of every user
    on the site, sorted by username ascending and case-insensitively so that a paged read visits each
    user exactly once — a sort that changed between pages would show some users twice and others never.
    With `usernames`, it returns just those users; `limit` and `offset` are ignored, and `missing` names
    the ones the site does not hold.

    **`missing` is why the named form exists.** The underlying SDK call is all-or-nothing: one unknown
    username fails the whole batch. A caller resolving a list of names needs to know *which* name is
    unknown, so this endpoint falls back to reading them individually and reports the answer rather than
    failing. The happy path still costs one engine call.

    **Never returns `socialSecurityNumber`.** The bean exposes it and `user(username,
    "socialSecurityNumber")` reads it, so its absence is a decision of this API rather than a limit of
    the SDK.

    **No text field is ever an empty string.** The bean spells "nothing" as `""` for most properties
    while `user(username, field)` evaluates to `null` for the same ones, so empty is mapped to `null`
    and this response reports what the engine reports. Measured on a live site 2026-09-05:
    `displayName`, `middleName`, `supervisorName`, `city`, `state`, `country`, `zipCode`, `phoneOffice`
    and `customField1` all came back `""` from the bean and `null` from the evaluator, while every non-
    empty value agreed exactly. A value that merely looks like an absence is still a value — `titleName`
    of `"None"` is a real string, and is returned as one.

    Args:
        usernames (str | Unset):
        limit (int | Unset):  Default: 50.
        offset (int | Unset):  Default: 0.
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PaginatedUserList
    """

    return sync_detailed(
        client=client,
        usernames=usernames,
        limit=limit,
        offset=offset,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    usernames: str | Unset = UNSET,
    limit: int | Unset = 50,
    offset: int | Unset = 0,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | PaginatedUserList]:
    """List users from the site's directory

     Reads the site's user directory. This operation only reads it; `POST /users` creates a user, and
    nothing here updates or deactivates one.

    **Two shapes, chosen by the query string.** With no `usernames`, this returns a page of every user
    on the site, sorted by username ascending and case-insensitively so that a paged read visits each
    user exactly once — a sort that changed between pages would show some users twice and others never.
    With `usernames`, it returns just those users; `limit` and `offset` are ignored, and `missing` names
    the ones the site does not hold.

    **`missing` is why the named form exists.** The underlying SDK call is all-or-nothing: one unknown
    username fails the whole batch. A caller resolving a list of names needs to know *which* name is
    unknown, so this endpoint falls back to reading them individually and reports the answer rather than
    failing. The happy path still costs one engine call.

    **Never returns `socialSecurityNumber`.** The bean exposes it and `user(username,
    "socialSecurityNumber")` reads it, so its absence is a decision of this API rather than a limit of
    the SDK.

    **No text field is ever an empty string.** The bean spells "nothing" as `""` for most properties
    while `user(username, field)` evaluates to `null` for the same ones, so empty is mapped to `null`
    and this response reports what the engine reports. Measured on a live site 2026-09-05:
    `displayName`, `middleName`, `supervisorName`, `city`, `state`, `country`, `zipCode`, `phoneOffice`
    and `customField1` all came back `""` from the bean and `null` from the evaluator, while every non-
    empty value agreed exactly. A value that merely looks like an absence is still a value — `titleName`
    of `"None"` is a real string, and is returned as one.

    Args:
        usernames (str | Unset):
        limit (int | Unset):  Default: 50.
        offset (int | Unset):  Default: 0.
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PaginatedUserList]
    """

    kwargs = _get_kwargs(
        usernames=usernames,
        limit=limit,
        offset=offset,
        x_appian_api_version=x_appian_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    usernames: str | Unset = UNSET,
    limit: int | Unset = 50,
    offset: int | Unset = 0,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | PaginatedUserList | None:
    """List users from the site's directory

     Reads the site's user directory. This operation only reads it; `POST /users` creates a user, and
    nothing here updates or deactivates one.

    **Two shapes, chosen by the query string.** With no `usernames`, this returns a page of every user
    on the site, sorted by username ascending and case-insensitively so that a paged read visits each
    user exactly once — a sort that changed between pages would show some users twice and others never.
    With `usernames`, it returns just those users; `limit` and `offset` are ignored, and `missing` names
    the ones the site does not hold.

    **`missing` is why the named form exists.** The underlying SDK call is all-or-nothing: one unknown
    username fails the whole batch. A caller resolving a list of names needs to know *which* name is
    unknown, so this endpoint falls back to reading them individually and reports the answer rather than
    failing. The happy path still costs one engine call.

    **Never returns `socialSecurityNumber`.** The bean exposes it and `user(username,
    "socialSecurityNumber")` reads it, so its absence is a decision of this API rather than a limit of
    the SDK.

    **No text field is ever an empty string.** The bean spells "nothing" as `""` for most properties
    while `user(username, field)` evaluates to `null` for the same ones, so empty is mapped to `null`
    and this response reports what the engine reports. Measured on a live site 2026-09-05:
    `displayName`, `middleName`, `supervisorName`, `city`, `state`, `country`, `zipCode`, `phoneOffice`
    and `customField1` all came back `""` from the bean and `null` from the evaluator, while every non-
    empty value agreed exactly. A value that merely looks like an absence is still a value — `titleName`
    of `"None"` is a real string, and is returned as one.

    Args:
        usernames (str | Unset):
        limit (int | Unset):  Default: 50.
        offset (int | Unset):  Default: 0.
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PaginatedUserList
    """

    return (
        await asyncio_detailed(
            client=client,
            usernames=usernames,
            limit=limit,
            offset=offset,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
