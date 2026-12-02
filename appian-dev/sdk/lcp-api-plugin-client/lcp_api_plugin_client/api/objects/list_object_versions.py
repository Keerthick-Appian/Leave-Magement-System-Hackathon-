from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.version_history_response import VersionHistoryResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    uuid: str,
    *,
    limit: int | Unset = 50,
    offset: int | Unset = 0,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["limit"] = limit

    params["offset"] = offset

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/objects/{uuid}/versions".format(
            uuid=quote(str(uuid), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | VersionHistoryResponse | None:
    if response.status_code == 200:
        response_200 = VersionHistoryResponse.from_dict(response.json())

        return response_200

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())

        return response_404

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | VersionHistoryResponse]:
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
    limit: int | Unset = 50,
    offset: int | Unset = 0,
) -> Response[Error | VersionHistoryResponse]:
    """List an object's version history

     Returns the version history metadata for any versionable design object. The server resolves the
    object type from the UUID — no type parameter needed.

    Each entry describes one saved version: an opaque, object-type-specific ``version`` token, whether
    it is the current version, and audit information (who saved it and when). To retrieve an object as
    of a past version, pass the ``version`` token verbatim to the object's typed GET endpoint via the
    ``version`` query parameter (e.g. GET /expression-rules/{uuid}?version=3). The typed response can
    then be re-saved via PUT to restore that configuration.

    This endpoint reads history without modifying the object. It is intended for the occasional "show me
    the history" or "look at an older version" request, not for routine reads.

    **Supported types:** content-backed objects (expression rules, interfaces, constants, integrations,
    connected systems, documents), RDBMS-backed objects (record types, sites, portals), Web APIs, and
    process models. For most types the ``version`` token is a monotonically increasing integer version
    number rendered as a string (e.g. "3"); for process models it is the dotted-decimal design version
    (e.g. "1.0", "1.3.0"). In all cases callers should treat the token as opaque and copy it verbatim
    rather than parsing or computing it.

    **Portals.** A portal's ``version`` token is a history position, and is passed to GET
    /portals/{uuid}?version= like any other type's. It is not the rotating ``versionId`` that GET
    /portals/{uuid} reports for optimistic concurrency.

    **Unsupported types:** object types that do not maintain a version history (e.g. groups, folders)
    return 404.

    **Paging:** version chains are unbounded — a frequently-saved object can have tens of thousands of
    versions — so results are paged. Use ``limit`` and ``offset``, and compare ``offset +
    len(versions)`` against ``total`` to tell whether more pages remain. The default page (newest 50) is
    what you want for a typical "show me the history" request; page further back only when you actually
    need older versions.

    Args:
        uuid (str):
        limit (int | Unset):  Default: 50.
        offset (int | Unset):  Default: 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | VersionHistoryResponse]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        limit=limit,
        offset=offset,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    uuid: str,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 50,
    offset: int | Unset = 0,
) -> Error | VersionHistoryResponse | None:
    """List an object's version history

     Returns the version history metadata for any versionable design object. The server resolves the
    object type from the UUID — no type parameter needed.

    Each entry describes one saved version: an opaque, object-type-specific ``version`` token, whether
    it is the current version, and audit information (who saved it and when). To retrieve an object as
    of a past version, pass the ``version`` token verbatim to the object's typed GET endpoint via the
    ``version`` query parameter (e.g. GET /expression-rules/{uuid}?version=3). The typed response can
    then be re-saved via PUT to restore that configuration.

    This endpoint reads history without modifying the object. It is intended for the occasional "show me
    the history" or "look at an older version" request, not for routine reads.

    **Supported types:** content-backed objects (expression rules, interfaces, constants, integrations,
    connected systems, documents), RDBMS-backed objects (record types, sites, portals), Web APIs, and
    process models. For most types the ``version`` token is a monotonically increasing integer version
    number rendered as a string (e.g. "3"); for process models it is the dotted-decimal design version
    (e.g. "1.0", "1.3.0"). In all cases callers should treat the token as opaque and copy it verbatim
    rather than parsing or computing it.

    **Portals.** A portal's ``version`` token is a history position, and is passed to GET
    /portals/{uuid}?version= like any other type's. It is not the rotating ``versionId`` that GET
    /portals/{uuid} reports for optimistic concurrency.

    **Unsupported types:** object types that do not maintain a version history (e.g. groups, folders)
    return 404.

    **Paging:** version chains are unbounded — a frequently-saved object can have tens of thousands of
    versions — so results are paged. Use ``limit`` and ``offset``, and compare ``offset +
    len(versions)`` against ``total`` to tell whether more pages remain. The default page (newest 50) is
    what you want for a typical "show me the history" request; page further back only when you actually
    need older versions.

    Args:
        uuid (str):
        limit (int | Unset):  Default: 50.
        offset (int | Unset):  Default: 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | VersionHistoryResponse
    """

    return sync_detailed(
        uuid=uuid,
        client=client,
        limit=limit,
        offset=offset,
    ).parsed


async def asyncio_detailed(
    uuid: str,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 50,
    offset: int | Unset = 0,
) -> Response[Error | VersionHistoryResponse]:
    """List an object's version history

     Returns the version history metadata for any versionable design object. The server resolves the
    object type from the UUID — no type parameter needed.

    Each entry describes one saved version: an opaque, object-type-specific ``version`` token, whether
    it is the current version, and audit information (who saved it and when). To retrieve an object as
    of a past version, pass the ``version`` token verbatim to the object's typed GET endpoint via the
    ``version`` query parameter (e.g. GET /expression-rules/{uuid}?version=3). The typed response can
    then be re-saved via PUT to restore that configuration.

    This endpoint reads history without modifying the object. It is intended for the occasional "show me
    the history" or "look at an older version" request, not for routine reads.

    **Supported types:** content-backed objects (expression rules, interfaces, constants, integrations,
    connected systems, documents), RDBMS-backed objects (record types, sites, portals), Web APIs, and
    process models. For most types the ``version`` token is a monotonically increasing integer version
    number rendered as a string (e.g. "3"); for process models it is the dotted-decimal design version
    (e.g. "1.0", "1.3.0"). In all cases callers should treat the token as opaque and copy it verbatim
    rather than parsing or computing it.

    **Portals.** A portal's ``version`` token is a history position, and is passed to GET
    /portals/{uuid}?version= like any other type's. It is not the rotating ``versionId`` that GET
    /portals/{uuid} reports for optimistic concurrency.

    **Unsupported types:** object types that do not maintain a version history (e.g. groups, folders)
    return 404.

    **Paging:** version chains are unbounded — a frequently-saved object can have tens of thousands of
    versions — so results are paged. Use ``limit`` and ``offset``, and compare ``offset +
    len(versions)`` against ``total`` to tell whether more pages remain. The default page (newest 50) is
    what you want for a typical "show me the history" request; page further back only when you actually
    need older versions.

    Args:
        uuid (str):
        limit (int | Unset):  Default: 50.
        offset (int | Unset):  Default: 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | VersionHistoryResponse]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        limit=limit,
        offset=offset,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    uuid: str,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 50,
    offset: int | Unset = 0,
) -> Error | VersionHistoryResponse | None:
    """List an object's version history

     Returns the version history metadata for any versionable design object. The server resolves the
    object type from the UUID — no type parameter needed.

    Each entry describes one saved version: an opaque, object-type-specific ``version`` token, whether
    it is the current version, and audit information (who saved it and when). To retrieve an object as
    of a past version, pass the ``version`` token verbatim to the object's typed GET endpoint via the
    ``version`` query parameter (e.g. GET /expression-rules/{uuid}?version=3). The typed response can
    then be re-saved via PUT to restore that configuration.

    This endpoint reads history without modifying the object. It is intended for the occasional "show me
    the history" or "look at an older version" request, not for routine reads.

    **Supported types:** content-backed objects (expression rules, interfaces, constants, integrations,
    connected systems, documents), RDBMS-backed objects (record types, sites, portals), Web APIs, and
    process models. For most types the ``version`` token is a monotonically increasing integer version
    number rendered as a string (e.g. "3"); for process models it is the dotted-decimal design version
    (e.g. "1.0", "1.3.0"). In all cases callers should treat the token as opaque and copy it verbatim
    rather than parsing or computing it.

    **Portals.** A portal's ``version`` token is a history position, and is passed to GET
    /portals/{uuid}?version= like any other type's. It is not the rotating ``versionId`` that GET
    /portals/{uuid} reports for optimistic concurrency.

    **Unsupported types:** object types that do not maintain a version history (e.g. groups, folders)
    return 404.

    **Paging:** version chains are unbounded — a frequently-saved object can have tens of thousands of
    versions — so results are paged. Use ``limit`` and ``offset``, and compare ``offset +
    len(versions)`` against ``total`` to tell whether more pages remain. The default page (newest 50) is
    what you want for a typical "show me the history" request; page further back only when you actually
    need older versions.

    Args:
        uuid (str):
        limit (int | Unset):  Default: 50.
        offset (int | Unset):  Default: 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | VersionHistoryResponse
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            client=client,
            limit=limit,
            offset=offset,
        )
    ).parsed
