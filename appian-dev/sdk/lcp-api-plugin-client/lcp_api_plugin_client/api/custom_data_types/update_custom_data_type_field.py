from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.custom_data_type_field_mutation_result import CustomDataTypeFieldMutationResult
from ...models.custom_data_type_field_request import CustomDataTypeFieldRequest
from ...models.error import Error
from ...types import UNSET, Response, Unset


def _get_kwargs(
    field_name: str,
    *,
    body: CustomDataTypeFieldRequest,
    type_reference: str,
    x_appian_api_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_appian_api_version, Unset):
        headers["X-Appian-Api-Version"] = x_appian_api_version

    params: dict[str, Any] = {}

    params["typeReference"] = type_reference

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/custom-data-types/fields/{field_name}".format(
            field_name=quote(str(field_name), safe=""),
        ),
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> CustomDataTypeFieldMutationResult | Error | None:
    if response.status_code == 200:
        response_200 = CustomDataTypeFieldMutationResult.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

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
) -> Response[CustomDataTypeFieldMutationResult | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    field_name: str,
    *,
    client: AuthenticatedClient | Client,
    body: CustomDataTypeFieldRequest,
    type_reference: str,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[CustomDataTypeFieldMutationResult | Error]:
    """Update a field on a custom data type

     Updates a field on a Custom Data Type (CDT). The field is identified by its current name in the
    path; ``name`` in the body is what it becomes.

    Properties the request does not mention are left as they are — that includes ``multiple``,
    ``primaryKey``, ``length``, and every JPA annotation this API cannot express (``@Column(name=...)``,
    ``@GeneratedValue``, ``@Temporal`` and the rest, which map the CDT to an existing database table).
    Replacing the field wholesale from the request would discard those irrecoverably, so an omitted
    property is a no-op rather than a reset. Send ``primaryKey: false`` to drop a primary key, or
    ``length: null`` to remove a Text field's length limit.

    **Implementation**: Backed by CustomDataTypeHandler.updateCustomDataTypeField()

    Args:
        field_name (str):
        type_reference (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (CustomDataTypeFieldRequest): Field definition for create/update operations.

            On create, an omitted property takes its documented default. On update, an omitted
            property leaves the field's current value alone — so these properties carry no schema-
            level ``default``, because absence has to reach the server as absence rather than as a
            value.

            **These five properties are the whole writable surface.** A read of a field reports its
            full persistence mapping — ``columnName``, ``nullable``, ``precision``, ``scale``,
            ``generatedValue``, ``lob``, ``temporal`` and the raw ``jpaAnnotations`` — and none of
            them can be set here.

            They are, however, **preserved**: an update writes only the properties named below and
            carries every other annotation forward untouched, so editing a field's length does not
            cost it its ``@Column(name)`` or its ``@GeneratedValue``. To change an annotation this
            endpoint cannot express, edit the CDT in the Appian Designer.

            Sending one of those read-only properties is **refused with a 400 naming it**, unless the
            value is identical to what a read reported. So a field can be read, edited in one writable
            property and sent back whole — that is the intended way to make a single change — while an
            attempt to alter a read-only property is an error rather than a silent no-op. On create
            there is nothing to echo, so stating any of them at all is refused.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CustomDataTypeFieldMutationResult | Error]
    """

    kwargs = _get_kwargs(
        field_name=field_name,
        body=body,
        type_reference=type_reference,
        x_appian_api_version=x_appian_api_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    field_name: str,
    *,
    client: AuthenticatedClient | Client,
    body: CustomDataTypeFieldRequest,
    type_reference: str,
    x_appian_api_version: str | Unset = UNSET,
) -> CustomDataTypeFieldMutationResult | Error | None:
    """Update a field on a custom data type

     Updates a field on a Custom Data Type (CDT). The field is identified by its current name in the
    path; ``name`` in the body is what it becomes.

    Properties the request does not mention are left as they are — that includes ``multiple``,
    ``primaryKey``, ``length``, and every JPA annotation this API cannot express (``@Column(name=...)``,
    ``@GeneratedValue``, ``@Temporal`` and the rest, which map the CDT to an existing database table).
    Replacing the field wholesale from the request would discard those irrecoverably, so an omitted
    property is a no-op rather than a reset. Send ``primaryKey: false`` to drop a primary key, or
    ``length: null`` to remove a Text field's length limit.

    **Implementation**: Backed by CustomDataTypeHandler.updateCustomDataTypeField()

    Args:
        field_name (str):
        type_reference (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (CustomDataTypeFieldRequest): Field definition for create/update operations.

            On create, an omitted property takes its documented default. On update, an omitted
            property leaves the field's current value alone — so these properties carry no schema-
            level ``default``, because absence has to reach the server as absence rather than as a
            value.

            **These five properties are the whole writable surface.** A read of a field reports its
            full persistence mapping — ``columnName``, ``nullable``, ``precision``, ``scale``,
            ``generatedValue``, ``lob``, ``temporal`` and the raw ``jpaAnnotations`` — and none of
            them can be set here.

            They are, however, **preserved**: an update writes only the properties named below and
            carries every other annotation forward untouched, so editing a field's length does not
            cost it its ``@Column(name)`` or its ``@GeneratedValue``. To change an annotation this
            endpoint cannot express, edit the CDT in the Appian Designer.

            Sending one of those read-only properties is **refused with a 400 naming it**, unless the
            value is identical to what a read reported. So a field can be read, edited in one writable
            property and sent back whole — that is the intended way to make a single change — while an
            attempt to alter a read-only property is an error rather than a silent no-op. On create
            there is nothing to echo, so stating any of them at all is refused.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CustomDataTypeFieldMutationResult | Error
    """

    return sync_detailed(
        field_name=field_name,
        client=client,
        body=body,
        type_reference=type_reference,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    field_name: str,
    *,
    client: AuthenticatedClient | Client,
    body: CustomDataTypeFieldRequest,
    type_reference: str,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[CustomDataTypeFieldMutationResult | Error]:
    """Update a field on a custom data type

     Updates a field on a Custom Data Type (CDT). The field is identified by its current name in the
    path; ``name`` in the body is what it becomes.

    Properties the request does not mention are left as they are — that includes ``multiple``,
    ``primaryKey``, ``length``, and every JPA annotation this API cannot express (``@Column(name=...)``,
    ``@GeneratedValue``, ``@Temporal`` and the rest, which map the CDT to an existing database table).
    Replacing the field wholesale from the request would discard those irrecoverably, so an omitted
    property is a no-op rather than a reset. Send ``primaryKey: false`` to drop a primary key, or
    ``length: null`` to remove a Text field's length limit.

    **Implementation**: Backed by CustomDataTypeHandler.updateCustomDataTypeField()

    Args:
        field_name (str):
        type_reference (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (CustomDataTypeFieldRequest): Field definition for create/update operations.

            On create, an omitted property takes its documented default. On update, an omitted
            property leaves the field's current value alone — so these properties carry no schema-
            level ``default``, because absence has to reach the server as absence rather than as a
            value.

            **These five properties are the whole writable surface.** A read of a field reports its
            full persistence mapping — ``columnName``, ``nullable``, ``precision``, ``scale``,
            ``generatedValue``, ``lob``, ``temporal`` and the raw ``jpaAnnotations`` — and none of
            them can be set here.

            They are, however, **preserved**: an update writes only the properties named below and
            carries every other annotation forward untouched, so editing a field's length does not
            cost it its ``@Column(name)`` or its ``@GeneratedValue``. To change an annotation this
            endpoint cannot express, edit the CDT in the Appian Designer.

            Sending one of those read-only properties is **refused with a 400 naming it**, unless the
            value is identical to what a read reported. So a field can be read, edited in one writable
            property and sent back whole — that is the intended way to make a single change — while an
            attempt to alter a read-only property is an error rather than a silent no-op. On create
            there is nothing to echo, so stating any of them at all is refused.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CustomDataTypeFieldMutationResult | Error]
    """

    kwargs = _get_kwargs(
        field_name=field_name,
        body=body,
        type_reference=type_reference,
        x_appian_api_version=x_appian_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    field_name: str,
    *,
    client: AuthenticatedClient | Client,
    body: CustomDataTypeFieldRequest,
    type_reference: str,
    x_appian_api_version: str | Unset = UNSET,
) -> CustomDataTypeFieldMutationResult | Error | None:
    """Update a field on a custom data type

     Updates a field on a Custom Data Type (CDT). The field is identified by its current name in the
    path; ``name`` in the body is what it becomes.

    Properties the request does not mention are left as they are — that includes ``multiple``,
    ``primaryKey``, ``length``, and every JPA annotation this API cannot express (``@Column(name=...)``,
    ``@GeneratedValue``, ``@Temporal`` and the rest, which map the CDT to an existing database table).
    Replacing the field wholesale from the request would discard those irrecoverably, so an omitted
    property is a no-op rather than a reset. Send ``primaryKey: false`` to drop a primary key, or
    ``length: null`` to remove a Text field's length limit.

    **Implementation**: Backed by CustomDataTypeHandler.updateCustomDataTypeField()

    Args:
        field_name (str):
        type_reference (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (CustomDataTypeFieldRequest): Field definition for create/update operations.

            On create, an omitted property takes its documented default. On update, an omitted
            property leaves the field's current value alone — so these properties carry no schema-
            level ``default``, because absence has to reach the server as absence rather than as a
            value.

            **These five properties are the whole writable surface.** A read of a field reports its
            full persistence mapping — ``columnName``, ``nullable``, ``precision``, ``scale``,
            ``generatedValue``, ``lob``, ``temporal`` and the raw ``jpaAnnotations`` — and none of
            them can be set here.

            They are, however, **preserved**: an update writes only the properties named below and
            carries every other annotation forward untouched, so editing a field's length does not
            cost it its ``@Column(name)`` or its ``@GeneratedValue``. To change an annotation this
            endpoint cannot express, edit the CDT in the Appian Designer.

            Sending one of those read-only properties is **refused with a 400 naming it**, unless the
            value is identical to what a read reported. So a field can be read, edited in one writable
            property and sent back whole — that is the intended way to make a single change — while an
            attempt to alter a read-only property is an error rather than a silent no-op. On create
            there is nothing to echo, so stating any of them at all is refused.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CustomDataTypeFieldMutationResult | Error
    """

    return (
        await asyncio_detailed(
            field_name=field_name,
            client=client,
            body=body,
            type_reference=type_reference,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
