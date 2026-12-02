from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.validation_response import ValidationResponse
from ...types import Response


def _get_kwargs(
    uuid: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/objects/{uuid}/validate".format(
            uuid=quote(str(uuid), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | ValidationResponse | None:
    if response.status_code == 200:
        response_200 = ValidationResponse.from_dict(response.json())

        return response_200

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
) -> Response[Error | ValidationResponse]:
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
) -> Response[Error | ValidationResponse]:
    """Validate a design object

     Validates a persisted design object without modifying it. Every expression field is validated
    (parse, discovery and eval).
    For a process model, structural diagnostics are included too: the platform's own process model
    validator, plus the checks the process modeler performs in the browser and no server-side validator
    repeats — a step with no outgoing flow, and an output mapped into a process variable of the wrong
    type.
    Read `warnings` as well as `errors`. A model whose only finding is a missing exit flow reports
    `hasErrors: false` and an empty `errors` list, with the finding in `warnings`, because such a model
    does save, publish and run.

    Args:
        uuid (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ValidationResponse]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    uuid: str,
    *,
    client: AuthenticatedClient | Client,
) -> Error | ValidationResponse | None:
    """Validate a design object

     Validates a persisted design object without modifying it. Every expression field is validated
    (parse, discovery and eval).
    For a process model, structural diagnostics are included too: the platform's own process model
    validator, plus the checks the process modeler performs in the browser and no server-side validator
    repeats — a step with no outgoing flow, and an output mapped into a process variable of the wrong
    type.
    Read `warnings` as well as `errors`. A model whose only finding is a missing exit flow reports
    `hasErrors: false` and an empty `errors` list, with the finding in `warnings`, because such a model
    does save, publish and run.

    Args:
        uuid (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ValidationResponse
    """

    return sync_detailed(
        uuid=uuid,
        client=client,
    ).parsed


async def asyncio_detailed(
    uuid: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | ValidationResponse]:
    """Validate a design object

     Validates a persisted design object without modifying it. Every expression field is validated
    (parse, discovery and eval).
    For a process model, structural diagnostics are included too: the platform's own process model
    validator, plus the checks the process modeler performs in the browser and no server-side validator
    repeats — a step with no outgoing flow, and an output mapped into a process variable of the wrong
    type.
    Read `warnings` as well as `errors`. A model whose only finding is a missing exit flow reports
    `hasErrors: false` and an empty `errors` list, with the finding in `warnings`, because such a model
    does save, publish and run.

    Args:
        uuid (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ValidationResponse]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    uuid: str,
    *,
    client: AuthenticatedClient | Client,
) -> Error | ValidationResponse | None:
    """Validate a design object

     Validates a persisted design object without modifying it. Every expression field is validated
    (parse, discovery and eval).
    For a process model, structural diagnostics are included too: the platform's own process model
    validator, plus the checks the process modeler performs in the browser and no server-side validator
    repeats — a step with no outgoing flow, and an output mapped into a process variable of the wrong
    type.
    Read `warnings` as well as `errors`. A model whose only finding is a missing exit flow reports
    `hasErrors: false` and an empty `errors` list, with the finding in `warnings`, because such a model
    does save, publish and run.

    Args:
        uuid (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ValidationResponse
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            client=client,
        )
    ).parsed
