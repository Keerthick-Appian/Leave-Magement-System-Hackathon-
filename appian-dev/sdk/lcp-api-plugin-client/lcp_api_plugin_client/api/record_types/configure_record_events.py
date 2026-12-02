from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.configure_record_events_request import ConfigureRecordEventsRequest
from ...models.error import Error
from ...models.record_event_config import RecordEventConfig
from ...types import UNSET, Response, Unset


def _get_kwargs(
    uuid: str,
    *,
    body: ConfigureRecordEventsRequest | Unset = UNSET,
    x_appian_api_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_appian_api_version, Unset):
        headers["X-Appian-Api-Version"] = x_appian_api_version

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/record-types/{uuid}/events".format(
            uuid=quote(str(uuid), safe=""),
        ),
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | RecordEventConfig | None:
    if response.status_code == 201:
        response_201 = RecordEventConfig.from_dict(response.json())

        return response_201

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


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | RecordEventConfig]:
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
    body: ConfigureRecordEventsRequest | Unset = UNSET,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | RecordEventConfig]:
    """Configure record events on a record type

     One-time setup that configures record events on the specified record type. Creates four supporting
    record types (Event History, Event Type Lookup, Reply Thread, Subscriber), wires relationships,
    copies security from the base record type, and persists the configuration.
    The base record type must use a database table as its source (not a view, web service, or process).
    Returns 409 if record events are already configured.
    Event types can be managed after initial setup by updating the data in the record type identified by
    eventTypeLookupRecordTypeUuid using the record data endpoints.

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (ConfigureRecordEventsRequest | Unset): Request body for configuring record events on
            a record type.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RecordEventConfig]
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
    body: ConfigureRecordEventsRequest | Unset = UNSET,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | RecordEventConfig | None:
    """Configure record events on a record type

     One-time setup that configures record events on the specified record type. Creates four supporting
    record types (Event History, Event Type Lookup, Reply Thread, Subscriber), wires relationships,
    copies security from the base record type, and persists the configuration.
    The base record type must use a database table as its source (not a view, web service, or process).
    Returns 409 if record events are already configured.
    Event types can be managed after initial setup by updating the data in the record type identified by
    eventTypeLookupRecordTypeUuid using the record data endpoints.

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (ConfigureRecordEventsRequest | Unset): Request body for configuring record events on
            a record type.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RecordEventConfig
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
    body: ConfigureRecordEventsRequest | Unset = UNSET,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | RecordEventConfig]:
    """Configure record events on a record type

     One-time setup that configures record events on the specified record type. Creates four supporting
    record types (Event History, Event Type Lookup, Reply Thread, Subscriber), wires relationships,
    copies security from the base record type, and persists the configuration.
    The base record type must use a database table as its source (not a view, web service, or process).
    Returns 409 if record events are already configured.
    Event types can be managed after initial setup by updating the data in the record type identified by
    eventTypeLookupRecordTypeUuid using the record data endpoints.

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (ConfigureRecordEventsRequest | Unset): Request body for configuring record events on
            a record type.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RecordEventConfig]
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
    body: ConfigureRecordEventsRequest | Unset = UNSET,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | RecordEventConfig | None:
    """Configure record events on a record type

     One-time setup that configures record events on the specified record type. Creates four supporting
    record types (Event History, Event Type Lookup, Reply Thread, Subscriber), wires relationships,
    copies security from the base record type, and persists the configuration.
    The base record type must use a database table as its source (not a view, web service, or process).
    Returns 409 if record events are already configured.
    Event types can be managed after initial setup by updating the data in the record type identified by
    eventTypeLookupRecordTypeUuid using the record data endpoints.

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (ConfigureRecordEventsRequest | Unset): Request body for configuring record events on
            a record type.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RecordEventConfig
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            client=client,
            body=body,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
