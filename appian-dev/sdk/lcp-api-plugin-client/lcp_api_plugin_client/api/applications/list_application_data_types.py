from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.data_type import DataType
from ...models.error import Error
from ...types import UNSET, Response, Unset


def _get_kwargs(
    app_uuid: str,
    *,
    x_appian_api_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_appian_api_version, Unset):
        headers["X-Appian-Api-Version"] = x_appian_api_version

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/applications/{app_uuid}/data-types".format(
            app_uuid=quote(str(app_uuid), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | list[DataType] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = DataType.from_dict(response_200_item_data)

            response_200.append(response_200_item)

        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())

        return response_403

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | list[DataType]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    app_uuid: str,
    *,
    client: AuthenticatedClient | Client,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | list[DataType]]:
    """List data types in an application

     Retrieves every custom data type (CDT) in a specific Appian application, each as its full definition
    including its fields.

    **Implementation**: Backed by DataTypeHandler.listApplicationDataTypes()

    Unlike the other `listApplication*` operations this returns whole definitions rather than a summary,
    and is neither paginated nor filterable. A data type's fields come off the same bean its name does,
    so a summary would cost exactly what this does and a client would then pay one request per type to
    get what it already had. The whole set is read in one engine call, and entries are sorted by
    qualified name.

    A name the application still lists that no type answers to — a deleted type, or one the caller
    cannot read — is omitted rather than failing the request.

    Args:
        app_uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | list[DataType]]
    """

    kwargs = _get_kwargs(
        app_uuid=app_uuid,
        x_appian_api_version=x_appian_api_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    app_uuid: str,
    *,
    client: AuthenticatedClient | Client,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | list[DataType] | None:
    """List data types in an application

     Retrieves every custom data type (CDT) in a specific Appian application, each as its full definition
    including its fields.

    **Implementation**: Backed by DataTypeHandler.listApplicationDataTypes()

    Unlike the other `listApplication*` operations this returns whole definitions rather than a summary,
    and is neither paginated nor filterable. A data type's fields come off the same bean its name does,
    so a summary would cost exactly what this does and a client would then pay one request per type to
    get what it already had. The whole set is read in one engine call, and entries are sorted by
    qualified name.

    A name the application still lists that no type answers to — a deleted type, or one the caller
    cannot read — is omitted rather than failing the request.

    Args:
        app_uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | list[DataType]
    """

    return sync_detailed(
        app_uuid=app_uuid,
        client=client,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    app_uuid: str,
    *,
    client: AuthenticatedClient | Client,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | list[DataType]]:
    """List data types in an application

     Retrieves every custom data type (CDT) in a specific Appian application, each as its full definition
    including its fields.

    **Implementation**: Backed by DataTypeHandler.listApplicationDataTypes()

    Unlike the other `listApplication*` operations this returns whole definitions rather than a summary,
    and is neither paginated nor filterable. A data type's fields come off the same bean its name does,
    so a summary would cost exactly what this does and a client would then pay one request per type to
    get what it already had. The whole set is read in one engine call, and entries are sorted by
    qualified name.

    A name the application still lists that no type answers to — a deleted type, or one the caller
    cannot read — is omitted rather than failing the request.

    Args:
        app_uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | list[DataType]]
    """

    kwargs = _get_kwargs(
        app_uuid=app_uuid,
        x_appian_api_version=x_appian_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    app_uuid: str,
    *,
    client: AuthenticatedClient | Client,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | list[DataType] | None:
    """List data types in an application

     Retrieves every custom data type (CDT) in a specific Appian application, each as its full definition
    including its fields.

    **Implementation**: Backed by DataTypeHandler.listApplicationDataTypes()

    Unlike the other `listApplication*` operations this returns whole definitions rather than a summary,
    and is neither paginated nor filterable. A data type's fields come off the same bean its name does,
    so a summary would cost exactly what this does and a client would then pay one request per type to
    get what it already had. The whole set is read in one engine call, and entries are sorted by
    qualified name.

    A name the application still lists that no type answers to — a deleted type, or one the caller
    cannot read — is omitted rather than failing the request.

    Args:
        app_uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | list[DataType]
    """

    return (
        await asyncio_detailed(
            app_uuid=app_uuid,
            client=client,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
