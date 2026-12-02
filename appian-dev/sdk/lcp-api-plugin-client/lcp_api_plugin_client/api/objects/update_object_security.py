from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.security_response import SecurityResponse
from ...models.security_update_request import SecurityUpdateRequest
from ...types import Response


def _get_kwargs(
    uuid: str,
    *,
    body: SecurityUpdateRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/objects/{uuid}/security".format(
            uuid=quote(str(uuid), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | SecurityResponse | None:
    if response.status_code == 200:
        response_200 = SecurityResponse.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())

        return response_403

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | SecurityResponse]:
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
    body: SecurityUpdateRequest,
) -> Response[Error | SecurityResponse]:
    """Update object security

     Changes the security role map for a design object. **A request changes only what it names.**
    Appian's own setters replace a role map wholesale, so this endpoint reads the stored map, applies
    the request over it, and writes the result back. Three levels of "not mentioned" are distinguished,
    and all three are load-bearing:

    * A **role the request does not list** keeps its groups and its users. So granting one
      group `viewer` cannot silently delete the `administrator` role, the deny roles, or a
      process model's `initiator`.

    * A **side the request leaves null** is untouched. `{"roleName": "viewer",
      "groupUuids": ["_e-0000e5bd-0e0e-8000-4d53-01075c01075c_103"]}` sets the groups and leaves the
    individual user
      grants alone — which is what lets a caller manage groups without having to know who
      holds the role directly.

    * An **empty array clears** that side. `"userNames": []` revokes every direct user
      grant on that role. This is the only way to remove one, and it is deliberately
      something a caller has to write out.


    `inheritSecurity` behaves the same way: absent leaves inheritance as it is, `true` or `false` sets
    it. It applies to content-backed objects only and is ignored elsewhere.

    Call `GET` first to see which roles the type has — the vocabulary differs per type and is listed on
    that operation. Naming a role the type does not have is a `400`, as is naming a group UUID that does
    not resolve; every UUID is resolved before anything is written, so an unknown one cannot leave a
    half-applied role map.

    **A change that would remove your own administrator access is refused with a `403`** rather than
    left to fail opaquely in the platform. The check is against what the write would leave in place, not
    against what the request names, so a request that says nothing about `administrator` does not trip
    it. A system administrator is exempt, because the platform grants them access regardless of the role
    map.

    The response is a fresh read of the role map, so a client can store the result rather than assume
    its request took effect verbatim.

    Args:
        uuid (str):
        body (SecurityUpdateRequest): A change to an object's role map. **Only what the request
            names changes.** A role the `roles` array does not list keeps its groups and its users;
            within a listed role, a null side is left alone and an empty array clears it; an absent
            `inheritSecurity` leaves inheritance as it is. See `updateObjectSecurity` for why, and for
            the refusals.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SecurityResponse]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    uuid: str,
    *,
    client: AuthenticatedClient | Client,
    body: SecurityUpdateRequest,
) -> Error | SecurityResponse | None:
    """Update object security

     Changes the security role map for a design object. **A request changes only what it names.**
    Appian's own setters replace a role map wholesale, so this endpoint reads the stored map, applies
    the request over it, and writes the result back. Three levels of "not mentioned" are distinguished,
    and all three are load-bearing:

    * A **role the request does not list** keeps its groups and its users. So granting one
      group `viewer` cannot silently delete the `administrator` role, the deny roles, or a
      process model's `initiator`.

    * A **side the request leaves null** is untouched. `{"roleName": "viewer",
      "groupUuids": ["_e-0000e5bd-0e0e-8000-4d53-01075c01075c_103"]}` sets the groups and leaves the
    individual user
      grants alone — which is what lets a caller manage groups without having to know who
      holds the role directly.

    * An **empty array clears** that side. `"userNames": []` revokes every direct user
      grant on that role. This is the only way to remove one, and it is deliberately
      something a caller has to write out.


    `inheritSecurity` behaves the same way: absent leaves inheritance as it is, `true` or `false` sets
    it. It applies to content-backed objects only and is ignored elsewhere.

    Call `GET` first to see which roles the type has — the vocabulary differs per type and is listed on
    that operation. Naming a role the type does not have is a `400`, as is naming a group UUID that does
    not resolve; every UUID is resolved before anything is written, so an unknown one cannot leave a
    half-applied role map.

    **A change that would remove your own administrator access is refused with a `403`** rather than
    left to fail opaquely in the platform. The check is against what the write would leave in place, not
    against what the request names, so a request that says nothing about `administrator` does not trip
    it. A system administrator is exempt, because the platform grants them access regardless of the role
    map.

    The response is a fresh read of the role map, so a client can store the result rather than assume
    its request took effect verbatim.

    Args:
        uuid (str):
        body (SecurityUpdateRequest): A change to an object's role map. **Only what the request
            names changes.** A role the `roles` array does not list keeps its groups and its users;
            within a listed role, a null side is left alone and an empty array clears it; an absent
            `inheritSecurity` leaves inheritance as it is. See `updateObjectSecurity` for why, and for
            the refusals.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SecurityResponse
    """

    return sync_detailed(
        uuid=uuid,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    uuid: str,
    *,
    client: AuthenticatedClient | Client,
    body: SecurityUpdateRequest,
) -> Response[Error | SecurityResponse]:
    """Update object security

     Changes the security role map for a design object. **A request changes only what it names.**
    Appian's own setters replace a role map wholesale, so this endpoint reads the stored map, applies
    the request over it, and writes the result back. Three levels of "not mentioned" are distinguished,
    and all three are load-bearing:

    * A **role the request does not list** keeps its groups and its users. So granting one
      group `viewer` cannot silently delete the `administrator` role, the deny roles, or a
      process model's `initiator`.

    * A **side the request leaves null** is untouched. `{"roleName": "viewer",
      "groupUuids": ["_e-0000e5bd-0e0e-8000-4d53-01075c01075c_103"]}` sets the groups and leaves the
    individual user
      grants alone — which is what lets a caller manage groups without having to know who
      holds the role directly.

    * An **empty array clears** that side. `"userNames": []` revokes every direct user
      grant on that role. This is the only way to remove one, and it is deliberately
      something a caller has to write out.


    `inheritSecurity` behaves the same way: absent leaves inheritance as it is, `true` or `false` sets
    it. It applies to content-backed objects only and is ignored elsewhere.

    Call `GET` first to see which roles the type has — the vocabulary differs per type and is listed on
    that operation. Naming a role the type does not have is a `400`, as is naming a group UUID that does
    not resolve; every UUID is resolved before anything is written, so an unknown one cannot leave a
    half-applied role map.

    **A change that would remove your own administrator access is refused with a `403`** rather than
    left to fail opaquely in the platform. The check is against what the write would leave in place, not
    against what the request names, so a request that says nothing about `administrator` does not trip
    it. A system administrator is exempt, because the platform grants them access regardless of the role
    map.

    The response is a fresh read of the role map, so a client can store the result rather than assume
    its request took effect verbatim.

    Args:
        uuid (str):
        body (SecurityUpdateRequest): A change to an object's role map. **Only what the request
            names changes.** A role the `roles` array does not list keeps its groups and its users;
            within a listed role, a null side is left alone and an empty array clears it; an absent
            `inheritSecurity` leaves inheritance as it is. See `updateObjectSecurity` for why, and for
            the refusals.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SecurityResponse]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    uuid: str,
    *,
    client: AuthenticatedClient | Client,
    body: SecurityUpdateRequest,
) -> Error | SecurityResponse | None:
    """Update object security

     Changes the security role map for a design object. **A request changes only what it names.**
    Appian's own setters replace a role map wholesale, so this endpoint reads the stored map, applies
    the request over it, and writes the result back. Three levels of "not mentioned" are distinguished,
    and all three are load-bearing:

    * A **role the request does not list** keeps its groups and its users. So granting one
      group `viewer` cannot silently delete the `administrator` role, the deny roles, or a
      process model's `initiator`.

    * A **side the request leaves null** is untouched. `{"roleName": "viewer",
      "groupUuids": ["_e-0000e5bd-0e0e-8000-4d53-01075c01075c_103"]}` sets the groups and leaves the
    individual user
      grants alone — which is what lets a caller manage groups without having to know who
      holds the role directly.

    * An **empty array clears** that side. `"userNames": []` revokes every direct user
      grant on that role. This is the only way to remove one, and it is deliberately
      something a caller has to write out.


    `inheritSecurity` behaves the same way: absent leaves inheritance as it is, `true` or `false` sets
    it. It applies to content-backed objects only and is ignored elsewhere.

    Call `GET` first to see which roles the type has — the vocabulary differs per type and is listed on
    that operation. Naming a role the type does not have is a `400`, as is naming a group UUID that does
    not resolve; every UUID is resolved before anything is written, so an unknown one cannot leave a
    half-applied role map.

    **A change that would remove your own administrator access is refused with a `403`** rather than
    left to fail opaquely in the platform. The check is against what the write would leave in place, not
    against what the request names, so a request that says nothing about `administrator` does not trip
    it. A system administrator is exempt, because the platform grants them access regardless of the role
    map.

    The response is a fresh read of the role map, so a client can store the result rather than assume
    its request took effect verbatim.

    Args:
        uuid (str):
        body (SecurityUpdateRequest): A change to an object's role map. **Only what the request
            names changes.** A role the `roles` array does not list keeps its groups and its users;
            within a listed role, a null side is left alone and an empty array clears it; an absent
            `inheritSecurity` leaves inheritance as it is. See `updateObjectSecurity` for why, and for
            the refusals.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SecurityResponse
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            client=client,
            body=body,
        )
    ).parsed
