from http import HTTPStatus
from typing import Any, cast

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.validate_design_objects_response_200 import ValidateDesignObjectsResponse200
from ...models.validate_design_objects_severity import ValidateDesignObjectsSeverity
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    object_uuid: str | Unset = UNSET,
    app_uuid: str | Unset = UNSET,
    package_uuid: str | Unset = UNSET,
    object_types: str | Unset = UNSET,
    severity: ValidateDesignObjectsSeverity | Unset = UNSET,
    include_dismissed: bool | Unset = False,
    verbose: bool | Unset = False,
    finding_key: str | Unset = UNSET,
    start_index: int | Unset = 0,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["objectUuid"] = object_uuid

    params["appUuid"] = app_uuid

    params["packageUuid"] = package_uuid

    params["objectTypes"] = object_types

    json_severity: str | Unset = UNSET
    if not isinstance(severity, Unset):
        json_severity = severity.value

    params["severity"] = json_severity

    params["includeDismissed"] = include_dismissed

    params["verbose"] = verbose

    params["findingKey"] = finding_key

    params["startIndex"] = start_index

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/quality/validate",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | ValidateDesignObjectsResponse200 | None:
    if response.status_code == 200:
        response_200 = ValidateDesignObjectsResponse200.from_dict(response.json())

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
) -> Response[Any | ValidateDesignObjectsResponse200]:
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
    object_types: str | Unset = UNSET,
    severity: ValidateDesignObjectsSeverity | Unset = UNSET,
    include_dismissed: bool | Unset = False,
    verbose: bool | Unset = False,
    finding_key: str | Unset = UNSET,
    start_index: int | Unset = 0,
) -> Response[Any | ValidateDesignObjectsResponse200]:
    """Validate design objects at three levels — check, test, and lint

     The single endpoint behind the validateDesignObjects tool. Orchestrates all three validation tiers
    in-process and returns the final shaped response:
    - check: validates every expression field (plus process-model structural diagnostics); reports
    errors and warnings.
    - test: runs expression-rule and interface test cases; reports failures.
    - lint: design-guidance findings (recommendations + security warnings from Appian's database) merged
    with static quality checks, aggregated by finding key.
    Provide objectUuid for a single object (returns a per-finding detail shape), appUuid for all objects
    in an app, or packageUuid for all objects in a package (both paginated and aggregated by key).
    Provide findingKey to list every object affected by one lint key across the whole app or package
    (runs lint only). All tiers evaluate without mutating state.

    Args:
        object_uuid (str | Unset):
        app_uuid (str | Unset):
        package_uuid (str | Unset):
        object_types (str | Unset):
        severity (ValidateDesignObjectsSeverity | Unset):
        include_dismissed (bool | Unset):  Default: False.
        verbose (bool | Unset):  Default: False.
        finding_key (str | Unset):
        start_index (int | Unset):  Default: 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ValidateDesignObjectsResponse200]
    """

    kwargs = _get_kwargs(
        object_uuid=object_uuid,
        app_uuid=app_uuid,
        package_uuid=package_uuid,
        object_types=object_types,
        severity=severity,
        include_dismissed=include_dismissed,
        verbose=verbose,
        finding_key=finding_key,
        start_index=start_index,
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
    object_types: str | Unset = UNSET,
    severity: ValidateDesignObjectsSeverity | Unset = UNSET,
    include_dismissed: bool | Unset = False,
    verbose: bool | Unset = False,
    finding_key: str | Unset = UNSET,
    start_index: int | Unset = 0,
) -> Any | ValidateDesignObjectsResponse200 | None:
    """Validate design objects at three levels — check, test, and lint

     The single endpoint behind the validateDesignObjects tool. Orchestrates all three validation tiers
    in-process and returns the final shaped response:
    - check: validates every expression field (plus process-model structural diagnostics); reports
    errors and warnings.
    - test: runs expression-rule and interface test cases; reports failures.
    - lint: design-guidance findings (recommendations + security warnings from Appian's database) merged
    with static quality checks, aggregated by finding key.
    Provide objectUuid for a single object (returns a per-finding detail shape), appUuid for all objects
    in an app, or packageUuid for all objects in a package (both paginated and aggregated by key).
    Provide findingKey to list every object affected by one lint key across the whole app or package
    (runs lint only). All tiers evaluate without mutating state.

    Args:
        object_uuid (str | Unset):
        app_uuid (str | Unset):
        package_uuid (str | Unset):
        object_types (str | Unset):
        severity (ValidateDesignObjectsSeverity | Unset):
        include_dismissed (bool | Unset):  Default: False.
        verbose (bool | Unset):  Default: False.
        finding_key (str | Unset):
        start_index (int | Unset):  Default: 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ValidateDesignObjectsResponse200
    """

    return sync_detailed(
        client=client,
        object_uuid=object_uuid,
        app_uuid=app_uuid,
        package_uuid=package_uuid,
        object_types=object_types,
        severity=severity,
        include_dismissed=include_dismissed,
        verbose=verbose,
        finding_key=finding_key,
        start_index=start_index,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    object_uuid: str | Unset = UNSET,
    app_uuid: str | Unset = UNSET,
    package_uuid: str | Unset = UNSET,
    object_types: str | Unset = UNSET,
    severity: ValidateDesignObjectsSeverity | Unset = UNSET,
    include_dismissed: bool | Unset = False,
    verbose: bool | Unset = False,
    finding_key: str | Unset = UNSET,
    start_index: int | Unset = 0,
) -> Response[Any | ValidateDesignObjectsResponse200]:
    """Validate design objects at three levels — check, test, and lint

     The single endpoint behind the validateDesignObjects tool. Orchestrates all three validation tiers
    in-process and returns the final shaped response:
    - check: validates every expression field (plus process-model structural diagnostics); reports
    errors and warnings.
    - test: runs expression-rule and interface test cases; reports failures.
    - lint: design-guidance findings (recommendations + security warnings from Appian's database) merged
    with static quality checks, aggregated by finding key.
    Provide objectUuid for a single object (returns a per-finding detail shape), appUuid for all objects
    in an app, or packageUuid for all objects in a package (both paginated and aggregated by key).
    Provide findingKey to list every object affected by one lint key across the whole app or package
    (runs lint only). All tiers evaluate without mutating state.

    Args:
        object_uuid (str | Unset):
        app_uuid (str | Unset):
        package_uuid (str | Unset):
        object_types (str | Unset):
        severity (ValidateDesignObjectsSeverity | Unset):
        include_dismissed (bool | Unset):  Default: False.
        verbose (bool | Unset):  Default: False.
        finding_key (str | Unset):
        start_index (int | Unset):  Default: 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ValidateDesignObjectsResponse200]
    """

    kwargs = _get_kwargs(
        object_uuid=object_uuid,
        app_uuid=app_uuid,
        package_uuid=package_uuid,
        object_types=object_types,
        severity=severity,
        include_dismissed=include_dismissed,
        verbose=verbose,
        finding_key=finding_key,
        start_index=start_index,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    object_uuid: str | Unset = UNSET,
    app_uuid: str | Unset = UNSET,
    package_uuid: str | Unset = UNSET,
    object_types: str | Unset = UNSET,
    severity: ValidateDesignObjectsSeverity | Unset = UNSET,
    include_dismissed: bool | Unset = False,
    verbose: bool | Unset = False,
    finding_key: str | Unset = UNSET,
    start_index: int | Unset = 0,
) -> Any | ValidateDesignObjectsResponse200 | None:
    """Validate design objects at three levels — check, test, and lint

     The single endpoint behind the validateDesignObjects tool. Orchestrates all three validation tiers
    in-process and returns the final shaped response:
    - check: validates every expression field (plus process-model structural diagnostics); reports
    errors and warnings.
    - test: runs expression-rule and interface test cases; reports failures.
    - lint: design-guidance findings (recommendations + security warnings from Appian's database) merged
    with static quality checks, aggregated by finding key.
    Provide objectUuid for a single object (returns a per-finding detail shape), appUuid for all objects
    in an app, or packageUuid for all objects in a package (both paginated and aggregated by key).
    Provide findingKey to list every object affected by one lint key across the whole app or package
    (runs lint only). All tiers evaluate without mutating state.

    Args:
        object_uuid (str | Unset):
        app_uuid (str | Unset):
        package_uuid (str | Unset):
        object_types (str | Unset):
        severity (ValidateDesignObjectsSeverity | Unset):
        include_dismissed (bool | Unset):  Default: False.
        verbose (bool | Unset):  Default: False.
        finding_key (str | Unset):
        start_index (int | Unset):  Default: 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ValidateDesignObjectsResponse200
    """

    return (
        await asyncio_detailed(
            client=client,
            object_uuid=object_uuid,
            app_uuid=app_uuid,
            package_uuid=package_uuid,
            object_types=object_types,
            severity=severity,
            include_dismissed=include_dismissed,
            verbose=verbose,
            finding_key=finding_key,
            start_index=start_index,
        )
    ).parsed
