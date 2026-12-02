from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.security_response import SecurityResponse
from ...types import Response


def _get_kwargs(
    uuid: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/objects/{uuid}/security".format(
            uuid=quote(str(uuid), safe=""),
        ),
    }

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
) -> Response[Error | SecurityResponse]:
    """Get object security

     Returns the security role map for any design object. The server resolves the object type from the
    UUID — no type parameter needed. Every role the object's type has is reported, assigned or not: an
    unassigned role arrives with empty `groupUuids` and `userNames`, which is a different statement from
    a role being absent (that means the type does not have it).

    **Which roles a type has.** Content-backed objects — constants, expression rules, interfaces,
    decisions, integrations, connected systems, documents, folders — and applications have six:
    `administrator`, `editor`, `viewer` and the three deny roles `deny_administrator`, `deny_editor`,
    `deny_viewer`. A deny entry is the only way to take access away from somebody a parent folder grants
    it to, so a client that reads and writes security must carry them. A process model has
    `administrator`, `editor`, `manager`, `viewer`, `initiator` and `explicit_non_member` (Appian's own
    name for its non-member entry, which is a different mechanism from a content deny role). A record
    type has `administrator`, `editor`, `viewer`, `data_steward` and `prod_data_steward`. Sites,
    portals, tempo reports and web APIs have `administrator`, `editor`, `viewer`. A group has
    `administrator` alone.

    **A process-model folder is the exception among folders.** It is not a Content object, so its roles
    are the process family's — `administrator`, `editor`, `manager`, `viewer`, `initiator`,
    `explicit_non_member` — and not content's six, and `inheritSecurity` and `parentFolderUuid` are
    `null` because it is in no content hierarchy. The other three kinds of folder are content and behave
    exactly as the paragraph above says. `objectType` tells the two apart: `process_model_folder` for
    this one, `folder` for the other three.

    **Users as well as groups.** `groupUuids` and `userNames` are both reported and both writable — a
    direct user grant is common in real applications, and an earlier version of this endpoint modelled
    only groups and destroyed them on every write.

    **The legacy auditor role is invisible here, by the platform's choice.** Appian's own read rewrites
    a site's, web API's, record type's or tempo report's auditor entry as a viewer entry before any
    caller sees it, so an auditor grant is reported as a viewer grant and writing that reading back
    makes it one. That is a property of the platform's read, not of this endpoint.

    A data type is refused with a `400`: it has no role map of its own, and its security is that of the
    applications containing it. Absence rather than an empty role list, because an empty list would read
    as "nobody has any role", which is false.

    Args:
        uuid (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SecurityResponse]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    uuid: str,
    *,
    client: AuthenticatedClient | Client,
) -> Error | SecurityResponse | None:
    """Get object security

     Returns the security role map for any design object. The server resolves the object type from the
    UUID — no type parameter needed. Every role the object's type has is reported, assigned or not: an
    unassigned role arrives with empty `groupUuids` and `userNames`, which is a different statement from
    a role being absent (that means the type does not have it).

    **Which roles a type has.** Content-backed objects — constants, expression rules, interfaces,
    decisions, integrations, connected systems, documents, folders — and applications have six:
    `administrator`, `editor`, `viewer` and the three deny roles `deny_administrator`, `deny_editor`,
    `deny_viewer`. A deny entry is the only way to take access away from somebody a parent folder grants
    it to, so a client that reads and writes security must carry them. A process model has
    `administrator`, `editor`, `manager`, `viewer`, `initiator` and `explicit_non_member` (Appian's own
    name for its non-member entry, which is a different mechanism from a content deny role). A record
    type has `administrator`, `editor`, `viewer`, `data_steward` and `prod_data_steward`. Sites,
    portals, tempo reports and web APIs have `administrator`, `editor`, `viewer`. A group has
    `administrator` alone.

    **A process-model folder is the exception among folders.** It is not a Content object, so its roles
    are the process family's — `administrator`, `editor`, `manager`, `viewer`, `initiator`,
    `explicit_non_member` — and not content's six, and `inheritSecurity` and `parentFolderUuid` are
    `null` because it is in no content hierarchy. The other three kinds of folder are content and behave
    exactly as the paragraph above says. `objectType` tells the two apart: `process_model_folder` for
    this one, `folder` for the other three.

    **Users as well as groups.** `groupUuids` and `userNames` are both reported and both writable — a
    direct user grant is common in real applications, and an earlier version of this endpoint modelled
    only groups and destroyed them on every write.

    **The legacy auditor role is invisible here, by the platform's choice.** Appian's own read rewrites
    a site's, web API's, record type's or tempo report's auditor entry as a viewer entry before any
    caller sees it, so an auditor grant is reported as a viewer grant and writing that reading back
    makes it one. That is a property of the platform's read, not of this endpoint.

    A data type is refused with a `400`: it has no role map of its own, and its security is that of the
    applications containing it. Absence rather than an empty role list, because an empty list would read
    as "nobody has any role", which is false.

    Args:
        uuid (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SecurityResponse
    """

    return sync_detailed(
        uuid=uuid,
        client=client,
    ).parsed


async def asyncio_detailed(
    uuid: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | SecurityResponse]:
    """Get object security

     Returns the security role map for any design object. The server resolves the object type from the
    UUID — no type parameter needed. Every role the object's type has is reported, assigned or not: an
    unassigned role arrives with empty `groupUuids` and `userNames`, which is a different statement from
    a role being absent (that means the type does not have it).

    **Which roles a type has.** Content-backed objects — constants, expression rules, interfaces,
    decisions, integrations, connected systems, documents, folders — and applications have six:
    `administrator`, `editor`, `viewer` and the three deny roles `deny_administrator`, `deny_editor`,
    `deny_viewer`. A deny entry is the only way to take access away from somebody a parent folder grants
    it to, so a client that reads and writes security must carry them. A process model has
    `administrator`, `editor`, `manager`, `viewer`, `initiator` and `explicit_non_member` (Appian's own
    name for its non-member entry, which is a different mechanism from a content deny role). A record
    type has `administrator`, `editor`, `viewer`, `data_steward` and `prod_data_steward`. Sites,
    portals, tempo reports and web APIs have `administrator`, `editor`, `viewer`. A group has
    `administrator` alone.

    **A process-model folder is the exception among folders.** It is not a Content object, so its roles
    are the process family's — `administrator`, `editor`, `manager`, `viewer`, `initiator`,
    `explicit_non_member` — and not content's six, and `inheritSecurity` and `parentFolderUuid` are
    `null` because it is in no content hierarchy. The other three kinds of folder are content and behave
    exactly as the paragraph above says. `objectType` tells the two apart: `process_model_folder` for
    this one, `folder` for the other three.

    **Users as well as groups.** `groupUuids` and `userNames` are both reported and both writable — a
    direct user grant is common in real applications, and an earlier version of this endpoint modelled
    only groups and destroyed them on every write.

    **The legacy auditor role is invisible here, by the platform's choice.** Appian's own read rewrites
    a site's, web API's, record type's or tempo report's auditor entry as a viewer entry before any
    caller sees it, so an auditor grant is reported as a viewer grant and writing that reading back
    makes it one. That is a property of the platform's read, not of this endpoint.

    A data type is refused with a `400`: it has no role map of its own, and its security is that of the
    applications containing it. Absence rather than an empty role list, because an empty list would read
    as "nobody has any role", which is false.

    Args:
        uuid (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SecurityResponse]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    uuid: str,
    *,
    client: AuthenticatedClient | Client,
) -> Error | SecurityResponse | None:
    """Get object security

     Returns the security role map for any design object. The server resolves the object type from the
    UUID — no type parameter needed. Every role the object's type has is reported, assigned or not: an
    unassigned role arrives with empty `groupUuids` and `userNames`, which is a different statement from
    a role being absent (that means the type does not have it).

    **Which roles a type has.** Content-backed objects — constants, expression rules, interfaces,
    decisions, integrations, connected systems, documents, folders — and applications have six:
    `administrator`, `editor`, `viewer` and the three deny roles `deny_administrator`, `deny_editor`,
    `deny_viewer`. A deny entry is the only way to take access away from somebody a parent folder grants
    it to, so a client that reads and writes security must carry them. A process model has
    `administrator`, `editor`, `manager`, `viewer`, `initiator` and `explicit_non_member` (Appian's own
    name for its non-member entry, which is a different mechanism from a content deny role). A record
    type has `administrator`, `editor`, `viewer`, `data_steward` and `prod_data_steward`. Sites,
    portals, tempo reports and web APIs have `administrator`, `editor`, `viewer`. A group has
    `administrator` alone.

    **A process-model folder is the exception among folders.** It is not a Content object, so its roles
    are the process family's — `administrator`, `editor`, `manager`, `viewer`, `initiator`,
    `explicit_non_member` — and not content's six, and `inheritSecurity` and `parentFolderUuid` are
    `null` because it is in no content hierarchy. The other three kinds of folder are content and behave
    exactly as the paragraph above says. `objectType` tells the two apart: `process_model_folder` for
    this one, `folder` for the other three.

    **Users as well as groups.** `groupUuids` and `userNames` are both reported and both writable — a
    direct user grant is common in real applications, and an earlier version of this endpoint modelled
    only groups and destroyed them on every write.

    **The legacy auditor role is invisible here, by the platform's choice.** Appian's own read rewrites
    a site's, web API's, record type's or tempo report's auditor entry as a viewer entry before any
    caller sees it, so an auditor grant is reported as a viewer grant and writing that reading back
    makes it one. That is a property of the platform's read, not of this endpoint.

    A data type is refused with a `400`: it has no role map of its own, and its security is that of the
    applications containing it. Absence rather than an empty role list, because an empty list would read
    as "nobody has any role", which is false.

    Args:
        uuid (str):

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
        )
    ).parsed
