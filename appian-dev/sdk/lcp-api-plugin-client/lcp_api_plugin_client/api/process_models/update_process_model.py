from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.process_model import ProcessModel
from ...models.update_process_model_request import UpdateProcessModelRequest
from ...types import UNSET, Response, Unset


def _get_kwargs(
    uuid: str,
    *,
    body: UpdateProcessModelRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_appian_api_version, Unset):
        headers["X-Appian-Api-Version"] = x_appian_api_version

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/process-models/{uuid}".format(
            uuid=quote(str(uuid), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | ProcessModel | None:
    if response.status_code == 200:
        response_200 = ProcessModel.from_dict(response.json())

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
) -> Response[Error | ProcessModel]:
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
    body: UpdateProcessModelRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | ProcessModel]:
    """Update a process model

     Partial update of an existing Appian Process Model. Only fields present in the request body are
    modified; omitted fields retain their existing values.

    **Implementation**: Backed by ProcessModelHandler.updateProcessModel()

    **Updatable Fields**:
    - name: Process model name (cannot be empty if provided)
    - description: Process model description
    - processVariables: Replaces all existing process variables
    - nodes: Replaces the entire node graph (same simplified schema as POST /process-models)
    - startForm: Start form configuration — either one {interfaceUuid, inputMap}, which is stored in the
    primary locale of the site, or a map of locale code to that; null to clear. Read back as the locale
    map either way.
    - lanes: Replaces all existing lanes. Node lane indices should reference the updated lanes array.

    **Note**: At least one field must be provided. The process model is saved and published after the
    update.

    **The update is atomic.** Appian's own publish validation runs before the save, so an update that
    would produce a model Appian could not publish is refused with a 400 carrying Appian's reasons, and
    nothing is written. This is the endpoint to use for a change that is only valid as a whole — adding
    an End event together with the flow into it, for instance, which POST /process-models/{uuid}/nodes
    cannot express.

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (UpdateProcessModelRequest): Request body for updating an existing process model. At
            least one field must be provided.
            Only the fields provided will be updated; other fields remain unchanged.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ProcessModel]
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
    body: UpdateProcessModelRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | ProcessModel | None:
    """Update a process model

     Partial update of an existing Appian Process Model. Only fields present in the request body are
    modified; omitted fields retain their existing values.

    **Implementation**: Backed by ProcessModelHandler.updateProcessModel()

    **Updatable Fields**:
    - name: Process model name (cannot be empty if provided)
    - description: Process model description
    - processVariables: Replaces all existing process variables
    - nodes: Replaces the entire node graph (same simplified schema as POST /process-models)
    - startForm: Start form configuration — either one {interfaceUuid, inputMap}, which is stored in the
    primary locale of the site, or a map of locale code to that; null to clear. Read back as the locale
    map either way.
    - lanes: Replaces all existing lanes. Node lane indices should reference the updated lanes array.

    **Note**: At least one field must be provided. The process model is saved and published after the
    update.

    **The update is atomic.** Appian's own publish validation runs before the save, so an update that
    would produce a model Appian could not publish is refused with a 400 carrying Appian's reasons, and
    nothing is written. This is the endpoint to use for a change that is only valid as a whole — adding
    an End event together with the flow into it, for instance, which POST /process-models/{uuid}/nodes
    cannot express.

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (UpdateProcessModelRequest): Request body for updating an existing process model. At
            least one field must be provided.
            Only the fields provided will be updated; other fields remain unchanged.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ProcessModel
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
    body: UpdateProcessModelRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | ProcessModel]:
    """Update a process model

     Partial update of an existing Appian Process Model. Only fields present in the request body are
    modified; omitted fields retain their existing values.

    **Implementation**: Backed by ProcessModelHandler.updateProcessModel()

    **Updatable Fields**:
    - name: Process model name (cannot be empty if provided)
    - description: Process model description
    - processVariables: Replaces all existing process variables
    - nodes: Replaces the entire node graph (same simplified schema as POST /process-models)
    - startForm: Start form configuration — either one {interfaceUuid, inputMap}, which is stored in the
    primary locale of the site, or a map of locale code to that; null to clear. Read back as the locale
    map either way.
    - lanes: Replaces all existing lanes. Node lane indices should reference the updated lanes array.

    **Note**: At least one field must be provided. The process model is saved and published after the
    update.

    **The update is atomic.** Appian's own publish validation runs before the save, so an update that
    would produce a model Appian could not publish is refused with a 400 carrying Appian's reasons, and
    nothing is written. This is the endpoint to use for a change that is only valid as a whole — adding
    an End event together with the flow into it, for instance, which POST /process-models/{uuid}/nodes
    cannot express.

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (UpdateProcessModelRequest): Request body for updating an existing process model. At
            least one field must be provided.
            Only the fields provided will be updated; other fields remain unchanged.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ProcessModel]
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
    body: UpdateProcessModelRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | ProcessModel | None:
    """Update a process model

     Partial update of an existing Appian Process Model. Only fields present in the request body are
    modified; omitted fields retain their existing values.

    **Implementation**: Backed by ProcessModelHandler.updateProcessModel()

    **Updatable Fields**:
    - name: Process model name (cannot be empty if provided)
    - description: Process model description
    - processVariables: Replaces all existing process variables
    - nodes: Replaces the entire node graph (same simplified schema as POST /process-models)
    - startForm: Start form configuration — either one {interfaceUuid, inputMap}, which is stored in the
    primary locale of the site, or a map of locale code to that; null to clear. Read back as the locale
    map either way.
    - lanes: Replaces all existing lanes. Node lane indices should reference the updated lanes array.

    **Note**: At least one field must be provided. The process model is saved and published after the
    update.

    **The update is atomic.** Appian's own publish validation runs before the save, so an update that
    would produce a model Appian could not publish is refused with a 400 carrying Appian's reasons, and
    nothing is written. This is the endpoint to use for a change that is only valid as a whole — adding
    an End event together with the flow into it, for instance, which POST /process-models/{uuid}/nodes
    cannot express.

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (UpdateProcessModelRequest): Request body for updating an existing process model. At
            least one field must be provided.
            Only the fields provided will be updated; other fields remain unchanged.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ProcessModel
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            client=client,
            body=body,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
