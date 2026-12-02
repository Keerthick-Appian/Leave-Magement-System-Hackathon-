from http import HTTPStatus
from typing import Any, cast

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_design_guidance_object_types_item import GetDesignGuidanceObjectTypesItem
from ...models.get_design_guidance_response_200 import GetDesignGuidanceResponse200
from ...models.get_design_guidance_severity import GetDesignGuidanceSeverity
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    object_uuid: str | Unset = UNSET,
    app_uuid: str | Unset = UNSET,
    package_uuid: str | Unset = UNSET,
    severity: GetDesignGuidanceSeverity | Unset = UNSET,
    include_dismissed: bool | Unset = False,
    object_types: list[GetDesignGuidanceObjectTypesItem] | Unset = UNSET,
    start_index: int | Unset = 0,
    limit: int | Unset = 50,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["objectUuid"] = object_uuid

    params["appUuid"] = app_uuid

    params["packageUuid"] = package_uuid

    json_severity: str | Unset = UNSET
    if not isinstance(severity, Unset):
        json_severity = severity.value

    params["severity"] = json_severity

    params["includeDismissed"] = include_dismissed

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
        "url": "/quality/design-guidance",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | GetDesignGuidanceResponse200 | None:
    if response.status_code == 200:
        response_200 = GetDesignGuidanceResponse200.from_dict(response.json())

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
) -> Response[Any | GetDesignGuidanceResponse200]:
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
    severity: GetDesignGuidanceSeverity | Unset = UNSET,
    include_dismissed: bool | Unset = False,
    object_types: list[GetDesignGuidanceObjectTypesItem] | Unset = UNSET,
    start_index: int | Unset = 0,
    limit: int | Unset = 50,
) -> Response[Any | GetDesignGuidanceResponse200]:
    """Get design guidance findings for an object, application, or package

     Reports design guidance findings (recommendations, warnings) for a single object, all objects in an
    application, or all objects in a package. Results come from Appian's pre-computed guidance database,
    reflecting the last time background guidance calculators ran.
    Provide objectUuid for a single object, appUuid for all objects in an app, packageUuid for all
    objects in a package, or both objectUuid and appUuid (which reports guidance for just that object).

    Args:
        object_uuid (str | Unset):
        app_uuid (str | Unset):
        package_uuid (str | Unset):
        severity (GetDesignGuidanceSeverity | Unset):
        include_dismissed (bool | Unset):  Default: False.
        object_types (list[GetDesignGuidanceObjectTypesItem] | Unset):
        start_index (int | Unset):  Default: 0.
        limit (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | GetDesignGuidanceResponse200]
    """

    kwargs = _get_kwargs(
        object_uuid=object_uuid,
        app_uuid=app_uuid,
        package_uuid=package_uuid,
        severity=severity,
        include_dismissed=include_dismissed,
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
    severity: GetDesignGuidanceSeverity | Unset = UNSET,
    include_dismissed: bool | Unset = False,
    object_types: list[GetDesignGuidanceObjectTypesItem] | Unset = UNSET,
    start_index: int | Unset = 0,
    limit: int | Unset = 50,
) -> Any | GetDesignGuidanceResponse200 | None:
    """Get design guidance findings for an object, application, or package

     Reports design guidance findings (recommendations, warnings) for a single object, all objects in an
    application, or all objects in a package. Results come from Appian's pre-computed guidance database,
    reflecting the last time background guidance calculators ran.
    Provide objectUuid for a single object, appUuid for all objects in an app, packageUuid for all
    objects in a package, or both objectUuid and appUuid (which reports guidance for just that object).

    Args:
        object_uuid (str | Unset):
        app_uuid (str | Unset):
        package_uuid (str | Unset):
        severity (GetDesignGuidanceSeverity | Unset):
        include_dismissed (bool | Unset):  Default: False.
        object_types (list[GetDesignGuidanceObjectTypesItem] | Unset):
        start_index (int | Unset):  Default: 0.
        limit (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | GetDesignGuidanceResponse200
    """

    return sync_detailed(
        client=client,
        object_uuid=object_uuid,
        app_uuid=app_uuid,
        package_uuid=package_uuid,
        severity=severity,
        include_dismissed=include_dismissed,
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
    severity: GetDesignGuidanceSeverity | Unset = UNSET,
    include_dismissed: bool | Unset = False,
    object_types: list[GetDesignGuidanceObjectTypesItem] | Unset = UNSET,
    start_index: int | Unset = 0,
    limit: int | Unset = 50,
) -> Response[Any | GetDesignGuidanceResponse200]:
    """Get design guidance findings for an object, application, or package

     Reports design guidance findings (recommendations, warnings) for a single object, all objects in an
    application, or all objects in a package. Results come from Appian's pre-computed guidance database,
    reflecting the last time background guidance calculators ran.
    Provide objectUuid for a single object, appUuid for all objects in an app, packageUuid for all
    objects in a package, or both objectUuid and appUuid (which reports guidance for just that object).

    Args:
        object_uuid (str | Unset):
        app_uuid (str | Unset):
        package_uuid (str | Unset):
        severity (GetDesignGuidanceSeverity | Unset):
        include_dismissed (bool | Unset):  Default: False.
        object_types (list[GetDesignGuidanceObjectTypesItem] | Unset):
        start_index (int | Unset):  Default: 0.
        limit (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | GetDesignGuidanceResponse200]
    """

    kwargs = _get_kwargs(
        object_uuid=object_uuid,
        app_uuid=app_uuid,
        package_uuid=package_uuid,
        severity=severity,
        include_dismissed=include_dismissed,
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
    severity: GetDesignGuidanceSeverity | Unset = UNSET,
    include_dismissed: bool | Unset = False,
    object_types: list[GetDesignGuidanceObjectTypesItem] | Unset = UNSET,
    start_index: int | Unset = 0,
    limit: int | Unset = 50,
) -> Any | GetDesignGuidanceResponse200 | None:
    """Get design guidance findings for an object, application, or package

     Reports design guidance findings (recommendations, warnings) for a single object, all objects in an
    application, or all objects in a package. Results come from Appian's pre-computed guidance database,
    reflecting the last time background guidance calculators ran.
    Provide objectUuid for a single object, appUuid for all objects in an app, packageUuid for all
    objects in a package, or both objectUuid and appUuid (which reports guidance for just that object).

    Args:
        object_uuid (str | Unset):
        app_uuid (str | Unset):
        package_uuid (str | Unset):
        severity (GetDesignGuidanceSeverity | Unset):
        include_dismissed (bool | Unset):  Default: False.
        object_types (list[GetDesignGuidanceObjectTypesItem] | Unset):
        start_index (int | Unset):  Default: 0.
        limit (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | GetDesignGuidanceResponse200
    """

    return (
        await asyncio_detailed(
            client=client,
            object_uuid=object_uuid,
            app_uuid=app_uuid,
            package_uuid=package_uuid,
            severity=severity,
            include_dismissed=include_dismissed,
            object_types=object_types,
            start_index=start_index,
            limit=limit,
        )
    ).parsed
