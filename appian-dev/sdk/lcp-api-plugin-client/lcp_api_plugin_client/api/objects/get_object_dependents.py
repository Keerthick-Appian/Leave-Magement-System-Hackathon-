from http import HTTPStatus
from typing import Any, cast

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.object_dependent_list import ObjectDependentList
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    object_: str,
    x_appian_api_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_appian_api_version, Unset):
        headers["X-Appian-Api-Version"] = x_appian_api_version

    params: dict[str, Any] = {}

    params["object"] = object_

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/objects/dependents",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | ObjectDependentList | None:
    if response.status_code == 200:
        response_200 = ObjectDependentList.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    if response.status_code == 503:
        response_503 = cast(Any, None)
        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | ObjectDependentList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    object_: str,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Any | ObjectDependentList]:
    """Get object dependents

     Returns every design object that references the given object — the impact analysis answer to "what
    breaks if I change or delete this".

    One parameter addresses every kind of design object. `object` takes either a design object UUID or a
    fully-qualified data type name; the server tells them apart by the leading brace, which a UUID never
    contains. This is not a convenience overload — it is the identifier space the dependency index
    itself uses, where a data type's identifier *is* its qualified name. The responses show it: a
    `DATA_TYPE` dependent reports a qualified name in its own `uuid` field, so the identifiers this
    endpoint returns are exactly the identifiers it accepts, and a reference graph can be walked hop by
    hop.

    For a UUID the server resolves the object type itself — no type parameter needed — using the same
    service cascade every other by-UUID endpoint uses, so any design object this API can address is
    answerable here: rules, interfaces, constants, decisions, integrations, documents, both kinds of
    content folder, process models and process-model folders, record types, applications, sites,
    connected systems, groups, web APIs, portals, data stores, translation sets and AI skills. An object
    the cascade identifies but the design object index has no type for is refused with 404 naming its
    type, rather than answered with an empty list. For a qualified name it resolves the type itself, and
    accepts any type that resolves, including system- and plugin-supplied ones. Dependency runs from the
    embedder to the type embedded: a CDT with a field of another type is that type's dependent, so ask
    about the embedded type to find the CDTs using it. A deleted type is refused with 404 rather than
    reported as having no dependents, because a deleted CDT is deactivated rather than removed and would
    otherwise answer with an empty list reading as "nothing uses this".

    Args:
        object_ (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ObjectDependentList]
    """

    kwargs = _get_kwargs(
        object_=object_,
        x_appian_api_version=x_appian_api_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    object_: str,
    x_appian_api_version: str | Unset = UNSET,
) -> Any | ObjectDependentList | None:
    """Get object dependents

     Returns every design object that references the given object — the impact analysis answer to "what
    breaks if I change or delete this".

    One parameter addresses every kind of design object. `object` takes either a design object UUID or a
    fully-qualified data type name; the server tells them apart by the leading brace, which a UUID never
    contains. This is not a convenience overload — it is the identifier space the dependency index
    itself uses, where a data type's identifier *is* its qualified name. The responses show it: a
    `DATA_TYPE` dependent reports a qualified name in its own `uuid` field, so the identifiers this
    endpoint returns are exactly the identifiers it accepts, and a reference graph can be walked hop by
    hop.

    For a UUID the server resolves the object type itself — no type parameter needed — using the same
    service cascade every other by-UUID endpoint uses, so any design object this API can address is
    answerable here: rules, interfaces, constants, decisions, integrations, documents, both kinds of
    content folder, process models and process-model folders, record types, applications, sites,
    connected systems, groups, web APIs, portals, data stores, translation sets and AI skills. An object
    the cascade identifies but the design object index has no type for is refused with 404 naming its
    type, rather than answered with an empty list. For a qualified name it resolves the type itself, and
    accepts any type that resolves, including system- and plugin-supplied ones. Dependency runs from the
    embedder to the type embedded: a CDT with a field of another type is that type's dependent, so ask
    about the embedded type to find the CDTs using it. A deleted type is refused with 404 rather than
    reported as having no dependents, because a deleted CDT is deactivated rather than removed and would
    otherwise answer with an empty list reading as "nothing uses this".

    Args:
        object_ (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ObjectDependentList
    """

    return sync_detailed(
        client=client,
        object_=object_,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    object_: str,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Any | ObjectDependentList]:
    """Get object dependents

     Returns every design object that references the given object — the impact analysis answer to "what
    breaks if I change or delete this".

    One parameter addresses every kind of design object. `object` takes either a design object UUID or a
    fully-qualified data type name; the server tells them apart by the leading brace, which a UUID never
    contains. This is not a convenience overload — it is the identifier space the dependency index
    itself uses, where a data type's identifier *is* its qualified name. The responses show it: a
    `DATA_TYPE` dependent reports a qualified name in its own `uuid` field, so the identifiers this
    endpoint returns are exactly the identifiers it accepts, and a reference graph can be walked hop by
    hop.

    For a UUID the server resolves the object type itself — no type parameter needed — using the same
    service cascade every other by-UUID endpoint uses, so any design object this API can address is
    answerable here: rules, interfaces, constants, decisions, integrations, documents, both kinds of
    content folder, process models and process-model folders, record types, applications, sites,
    connected systems, groups, web APIs, portals, data stores, translation sets and AI skills. An object
    the cascade identifies but the design object index has no type for is refused with 404 naming its
    type, rather than answered with an empty list. For a qualified name it resolves the type itself, and
    accepts any type that resolves, including system- and plugin-supplied ones. Dependency runs from the
    embedder to the type embedded: a CDT with a field of another type is that type's dependent, so ask
    about the embedded type to find the CDTs using it. A deleted type is refused with 404 rather than
    reported as having no dependents, because a deleted CDT is deactivated rather than removed and would
    otherwise answer with an empty list reading as "nothing uses this".

    Args:
        object_ (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ObjectDependentList]
    """

    kwargs = _get_kwargs(
        object_=object_,
        x_appian_api_version=x_appian_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    object_: str,
    x_appian_api_version: str | Unset = UNSET,
) -> Any | ObjectDependentList | None:
    """Get object dependents

     Returns every design object that references the given object — the impact analysis answer to "what
    breaks if I change or delete this".

    One parameter addresses every kind of design object. `object` takes either a design object UUID or a
    fully-qualified data type name; the server tells them apart by the leading brace, which a UUID never
    contains. This is not a convenience overload — it is the identifier space the dependency index
    itself uses, where a data type's identifier *is* its qualified name. The responses show it: a
    `DATA_TYPE` dependent reports a qualified name in its own `uuid` field, so the identifiers this
    endpoint returns are exactly the identifiers it accepts, and a reference graph can be walked hop by
    hop.

    For a UUID the server resolves the object type itself — no type parameter needed — using the same
    service cascade every other by-UUID endpoint uses, so any design object this API can address is
    answerable here: rules, interfaces, constants, decisions, integrations, documents, both kinds of
    content folder, process models and process-model folders, record types, applications, sites,
    connected systems, groups, web APIs, portals, data stores, translation sets and AI skills. An object
    the cascade identifies but the design object index has no type for is refused with 404 naming its
    type, rather than answered with an empty list. For a qualified name it resolves the type itself, and
    accepts any type that resolves, including system- and plugin-supplied ones. Dependency runs from the
    embedder to the type embedded: a CDT with a field of another type is that type's dependent, so ask
    about the embedded type to find the CDTs using it. A deleted type is refused with 404 rather than
    reported as having no dependents, because a deleted CDT is deactivated rather than removed and would
    otherwise answer with an empty list reading as "nothing uses this".

    Args:
        object_ (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ObjectDependentList
    """

    return (
        await asyncio_detailed(
            client=client,
            object_=object_,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
