from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.business_process_field import BusinessProcessField
from ...models.business_process_field_create import BusinessProcessFieldCreate
from ...models.error_response import ErrorResponse
from ...types import Response


def _get_kwargs(
    appian_id: str,
    *,
    body: list[BusinessProcessFieldCreate],
    x_appian_api_version: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["X-Appian-Api-Version"] = x_appian_api_version

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/design-objects/business-processes/{appian_id}/event-fields".format(
            appian_id=quote(str(appian_id), safe=""),
        ),
    }

    _kwargs["json"] = []
    for body_item_data in body:
        body_item = body_item_data.to_dict()
        _kwargs["json"].append(body_item)

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | list[BusinessProcessField] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = BusinessProcessField.from_dict(response_200_item_data)

            response_200.append(response_200_item)

        return response_200

    if response.status_code == 400:
        response_400 = ErrorResponse.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = ErrorResponse.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = ErrorResponse.from_dict(response.json())

        return response_403

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ErrorResponse | list[BusinessProcessField]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    appian_id: str,
    *,
    client: AuthenticatedClient,
    body: list[BusinessProcessFieldCreate],
    x_appian_api_version: str,
) -> Response[ErrorResponse | list[BusinessProcessField]]:
    """Replace all EVENT fields

     Full replacement of the EVENT dataset's field mappings. Requires Data Steward access to the record
    types used in the process.

    Args:
        appian_id (str):
        x_appian_api_version (str):  Example: 2026-01-08.
        body (list[BusinessProcessFieldCreate]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | list[BusinessProcessField]]
    """

    kwargs = _get_kwargs(
        appian_id=appian_id,
        body=body,
        x_appian_api_version=x_appian_api_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    appian_id: str,
    *,
    client: AuthenticatedClient,
    body: list[BusinessProcessFieldCreate],
    x_appian_api_version: str,
) -> ErrorResponse | list[BusinessProcessField] | None:
    """Replace all EVENT fields

     Full replacement of the EVENT dataset's field mappings. Requires Data Steward access to the record
    types used in the process.

    Args:
        appian_id (str):
        x_appian_api_version (str):  Example: 2026-01-08.
        body (list[BusinessProcessFieldCreate]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | list[BusinessProcessField]
    """

    return sync_detailed(
        appian_id=appian_id,
        client=client,
        body=body,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    appian_id: str,
    *,
    client: AuthenticatedClient,
    body: list[BusinessProcessFieldCreate],
    x_appian_api_version: str,
) -> Response[ErrorResponse | list[BusinessProcessField]]:
    """Replace all EVENT fields

     Full replacement of the EVENT dataset's field mappings. Requires Data Steward access to the record
    types used in the process.

    Args:
        appian_id (str):
        x_appian_api_version (str):  Example: 2026-01-08.
        body (list[BusinessProcessFieldCreate]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | list[BusinessProcessField]]
    """

    kwargs = _get_kwargs(
        appian_id=appian_id,
        body=body,
        x_appian_api_version=x_appian_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    appian_id: str,
    *,
    client: AuthenticatedClient,
    body: list[BusinessProcessFieldCreate],
    x_appian_api_version: str,
) -> ErrorResponse | list[BusinessProcessField] | None:
    """Replace all EVENT fields

     Full replacement of the EVENT dataset's field mappings. Requires Data Steward access to the record
    types used in the process.

    Args:
        appian_id (str):
        x_appian_api_version (str):  Example: 2026-01-08.
        body (list[BusinessProcessFieldCreate]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | list[BusinessProcessField]
    """

    return (
        await asyncio_detailed(
            appian_id=appian_id,
            client=client,
            body=body,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
