from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.data_type import DataType
from ...models.error import Error
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    qualified_name: str,
    x_appian_api_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_appian_api_version, Unset):
        headers["X-Appian-Api-Version"] = x_appian_api_version

    params: dict[str, Any] = {}

    params["qualifiedName"] = qualified_name

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/data-types",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> DataType | Error | None:
    if response.status_code == 200:
        response_200 = DataType.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())

        return response_403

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[DataType | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    qualified_name: str,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[DataType | Error]:
    """Get a data type by qualified name

     Retrieves one custom data type (CDT) — its fields, their types, and their multiplicity.

    **Implementation**: Backed by DataTypeHandler.getDataType()

    **The identity is a qualified name, and it is a query parameter for a reason.** A data type is the
    one design object in this API that is not addressed by an Appian UUID: the product's own identity
    for one is a `javax.xml.namespace.QName`, and its UUID accessor returns the string
    `{namespace}LocalName`. That string is what this operation takes, what the `uuid` field of the
    response carries, and what a manifest entry and a `POST /objects/batch` item use for a data type.

    It is passed as `qualifiedName` rather than as a path segment because a qualified name can contain a
    slash — a type imported from an XSD has a namespace like `http://example.invalid/schema` — and a
    percent-encoded slash in a path is rejected by the servlet container with a `400` before the request
    reaches the plugin. A query parameter is the only spelling that works for every data type rather
    than only for the `urn:` ones.

    **There is no write counterpart.** Creating or updating a data type writes an XSD through the
    platform's own schema writer, which is separate work; a client can download a data type and cannot
    round-trip one. Relatedly, `fields` includes inherited fields, base type's first, and does not mark
    which are which — complete for evaluating an expression against the type, insufficient for writing
    the type back.

    Args:
        qualified_name (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DataType | Error]
    """

    kwargs = _get_kwargs(
        qualified_name=qualified_name,
        x_appian_api_version=x_appian_api_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    qualified_name: str,
    x_appian_api_version: str | Unset = UNSET,
) -> DataType | Error | None:
    """Get a data type by qualified name

     Retrieves one custom data type (CDT) — its fields, their types, and their multiplicity.

    **Implementation**: Backed by DataTypeHandler.getDataType()

    **The identity is a qualified name, and it is a query parameter for a reason.** A data type is the
    one design object in this API that is not addressed by an Appian UUID: the product's own identity
    for one is a `javax.xml.namespace.QName`, and its UUID accessor returns the string
    `{namespace}LocalName`. That string is what this operation takes, what the `uuid` field of the
    response carries, and what a manifest entry and a `POST /objects/batch` item use for a data type.

    It is passed as `qualifiedName` rather than as a path segment because a qualified name can contain a
    slash — a type imported from an XSD has a namespace like `http://example.invalid/schema` — and a
    percent-encoded slash in a path is rejected by the servlet container with a `400` before the request
    reaches the plugin. A query parameter is the only spelling that works for every data type rather
    than only for the `urn:` ones.

    **There is no write counterpart.** Creating or updating a data type writes an XSD through the
    platform's own schema writer, which is separate work; a client can download a data type and cannot
    round-trip one. Relatedly, `fields` includes inherited fields, base type's first, and does not mark
    which are which — complete for evaluating an expression against the type, insufficient for writing
    the type back.

    Args:
        qualified_name (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DataType | Error
    """

    return sync_detailed(
        client=client,
        qualified_name=qualified_name,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    qualified_name: str,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[DataType | Error]:
    """Get a data type by qualified name

     Retrieves one custom data type (CDT) — its fields, their types, and their multiplicity.

    **Implementation**: Backed by DataTypeHandler.getDataType()

    **The identity is a qualified name, and it is a query parameter for a reason.** A data type is the
    one design object in this API that is not addressed by an Appian UUID: the product's own identity
    for one is a `javax.xml.namespace.QName`, and its UUID accessor returns the string
    `{namespace}LocalName`. That string is what this operation takes, what the `uuid` field of the
    response carries, and what a manifest entry and a `POST /objects/batch` item use for a data type.

    It is passed as `qualifiedName` rather than as a path segment because a qualified name can contain a
    slash — a type imported from an XSD has a namespace like `http://example.invalid/schema` — and a
    percent-encoded slash in a path is rejected by the servlet container with a `400` before the request
    reaches the plugin. A query parameter is the only spelling that works for every data type rather
    than only for the `urn:` ones.

    **There is no write counterpart.** Creating or updating a data type writes an XSD through the
    platform's own schema writer, which is separate work; a client can download a data type and cannot
    round-trip one. Relatedly, `fields` includes inherited fields, base type's first, and does not mark
    which are which — complete for evaluating an expression against the type, insufficient for writing
    the type back.

    Args:
        qualified_name (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DataType | Error]
    """

    kwargs = _get_kwargs(
        qualified_name=qualified_name,
        x_appian_api_version=x_appian_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    qualified_name: str,
    x_appian_api_version: str | Unset = UNSET,
) -> DataType | Error | None:
    """Get a data type by qualified name

     Retrieves one custom data type (CDT) — its fields, their types, and their multiplicity.

    **Implementation**: Backed by DataTypeHandler.getDataType()

    **The identity is a qualified name, and it is a query parameter for a reason.** A data type is the
    one design object in this API that is not addressed by an Appian UUID: the product's own identity
    for one is a `javax.xml.namespace.QName`, and its UUID accessor returns the string
    `{namespace}LocalName`. That string is what this operation takes, what the `uuid` field of the
    response carries, and what a manifest entry and a `POST /objects/batch` item use for a data type.

    It is passed as `qualifiedName` rather than as a path segment because a qualified name can contain a
    slash — a type imported from an XSD has a namespace like `http://example.invalid/schema` — and a
    percent-encoded slash in a path is rejected by the servlet container with a `400` before the request
    reaches the plugin. A query parameter is the only spelling that works for every data type rather
    than only for the `urn:` ones.

    **There is no write counterpart.** Creating or updating a data type writes an XSD through the
    platform's own schema writer, which is separate work; a client can download a data type and cannot
    round-trip one. Relatedly, `fields` includes inherited fields, base type's first, and does not mark
    which are which — complete for evaluating an expression against the type, insufficient for writing
    the type back.

    Args:
        qualified_name (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DataType | Error
    """

    return (
        await asyncio_detailed(
            client=client,
            qualified_name=qualified_name,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
