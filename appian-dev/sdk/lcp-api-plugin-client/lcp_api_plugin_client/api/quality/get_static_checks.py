from http import HTTPStatus
from typing import Any, cast

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_static_checks_object_types_item import GetStaticChecksObjectTypesItem
from ...models.get_static_checks_response_200 import GetStaticChecksResponse200
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    object_uuid: str | Unset = UNSET,
    app_uuid: str | Unset = UNSET,
    package_uuid: str | Unset = UNSET,
    object_types: list[GetStaticChecksObjectTypesItem] | Unset = UNSET,
    start_index: int | Unset = 0,
    limit: int | Unset = 50,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["objectUuid"] = object_uuid

    params["appUuid"] = app_uuid

    params["packageUuid"] = package_uuid

    json_object_types: list[str] | Unset = UNSET
    if not isinstance(object_types, Unset):
        json_object_types = []
        for object_types_item_data in object_types:
            object_types_item = object_types_item_data.value
            json_object_types.append(object_types_item)

    params["objectTypes"] = json_object_types

    params["startIndex"] = start_index

    params["limit"] = limit

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/quality/static-checks",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | GetStaticChecksResponse200 | None:
    if response.status_code == 200:
        response_200 = GetStaticChecksResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 403:
        response_403 = cast(Any, None)
        return response_403

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | GetStaticChecksResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    object_uuid: str | Unset = UNSET,
    app_uuid: str | Unset = UNSET,
    package_uuid: str | Unset = UNSET,
    object_types: list[GetStaticChecksObjectTypesItem] | Unset = UNSET,
    start_index: int | Unset = 0,
    limit: int | Unset = 50,
) -> Response[Any | GetStaticChecksResponse200]:
    """Get static quality-check findings for an object, application, or package

     Reports static quality-check findings (descriptions, naming conventions, security configuration,
    test coverage, and type-specific checks) for a single object, all objects in an application, or all
    objects in a package. The checks are computed in-process on each request by the per-type quality
    checkers — distinct from the design-guidance tier, which is served from Appian's pre-computed
    guidance database.
    Provide objectUuid for a single object, appUuid for all objects in an app, or packageUuid for all
    objects in a package.

    Args:
        object_uuid (str | Unset):
        app_uuid (str | Unset):
        package_uuid (str | Unset):
        object_types (list[GetStaticChecksObjectTypesItem] | Unset):
        start_index (int | Unset):  Default: 0.
        limit (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | GetStaticChecksResponse200]
    """

    kwargs = _get_kwargs(
        object_uuid=object_uuid,
        app_uuid=app_uuid,
        package_uuid=package_uuid,
        object_types=object_types,
        start_index=start_index,
        limit=limit,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    object_uuid: str | Unset = UNSET,
    app_uuid: str | Unset = UNSET,
    package_uuid: str | Unset = UNSET,
    object_types: list[GetStaticChecksObjectTypesItem] | Unset = UNSET,
    start_index: int | Unset = 0,
    limit: int | Unset = 50,
) -> Any | GetStaticChecksResponse200 | None:
    """Get static quality-check findings for an object, application, or package

     Reports static quality-check findings (descriptions, naming conventions, security configuration,
    test coverage, and type-specific checks) for a single object, all objects in an application, or all
    objects in a package. The checks are computed in-process on each request by the per-type quality
    checkers — distinct from the design-guidance tier, which is served from Appian's pre-computed
    guidance database.
    Provide objectUuid for a single object, appUuid for all objects in an app, or packageUuid for all
    objects in a package.

    Args:
        object_uuid (str | Unset):
        app_uuid (str | Unset):
        package_uuid (str | Unset):
        object_types (list[GetStaticChecksObjectTypesItem] | Unset):
        start_index (int | Unset):  Default: 0.
        limit (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | GetStaticChecksResponse200
    """

    return sync_detailed(
        client=client,
        object_uuid=object_uuid,
        app_uuid=app_uuid,
        package_uuid=package_uuid,
        object_types=object_types,
        start_index=start_index,
        limit=limit,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    object_uuid: str | Unset = UNSET,
    app_uuid: str | Unset = UNSET,
    package_uuid: str | Unset = UNSET,
    object_types: list[GetStaticChecksObjectTypesItem] | Unset = UNSET,
    start_index: int | Unset = 0,
    limit: int | Unset = 50,
) -> Response[Any | GetStaticChecksResponse200]:
    """Get static quality-check findings for an object, application, or package

     Reports static quality-check findings (descriptions, naming conventions, security configuration,
    test coverage, and type-specific checks) for a single object, all objects in an application, or all
    objects in a package. The checks are computed in-process on each request by the per-type quality
    checkers — distinct from the design-guidance tier, which is served from Appian's pre-computed
    guidance database.
    Provide objectUuid for a single object, appUuid for all objects in an app, or packageUuid for all
    objects in a package.

    Args:
        object_uuid (str | Unset):
        app_uuid (str | Unset):
        package_uuid (str | Unset):
        object_types (list[GetStaticChecksObjectTypesItem] | Unset):
        start_index (int | Unset):  Default: 0.
        limit (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | GetStaticChecksResponse200]
    """

    kwargs = _get_kwargs(
        object_uuid=object_uuid,
        app_uuid=app_uuid,
        package_uuid=package_uuid,
        object_types=object_types,
        start_index=start_index,
        limit=limit,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    object_uuid: str | Unset = UNSET,
    app_uuid: str | Unset = UNSET,
    package_uuid: str | Unset = UNSET,
    object_types: list[GetStaticChecksObjectTypesItem] | Unset = UNSET,
    start_index: int | Unset = 0,
    limit: int | Unset = 50,
) -> Any | GetStaticChecksResponse200 | None:
    """Get static quality-check findings for an object, application, or package

     Reports static quality-check findings (descriptions, naming conventions, security configuration,
    test coverage, and type-specific checks) for a single object, all objects in an application, or all
    objects in a package. The checks are computed in-process on each request by the per-type quality
    checkers — distinct from the design-guidance tier, which is served from Appian's pre-computed
    guidance database.
    Provide objectUuid for a single object, appUuid for all objects in an app, or packageUuid for all
    objects in a package.

    Args:
        object_uuid (str | Unset):
        app_uuid (str | Unset):
        package_uuid (str | Unset):
        object_types (list[GetStaticChecksObjectTypesItem] | Unset):
        start_index (int | Unset):  Default: 0.
        limit (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | GetStaticChecksResponse200
    """

    return (
        await asyncio_detailed(
            client=client,
            object_uuid=object_uuid,
            app_uuid=app_uuid,
            package_uuid=package_uuid,
            object_types=object_types,
            start_index=start_index,
            limit=limit,
        )
    ).parsed
