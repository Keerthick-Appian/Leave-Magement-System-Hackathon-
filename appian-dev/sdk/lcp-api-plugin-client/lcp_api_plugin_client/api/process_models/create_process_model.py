from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.create_process_model_request import CreateProcessModelRequest
from ...models.error import Error
from ...models.process_model import ProcessModel
from ...types import Response


def _get_kwargs(
    *,
    body: CreateProcessModelRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/process-models",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | ProcessModel | None:
    if response.status_code == 201:
        response_201 = ProcessModel.from_dict(response.json())

        return response_201

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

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
    *,
    client: AuthenticatedClient | Client,
    body: CreateProcessModelRequest,
) -> Response[Error | ProcessModel]:
    """Create a new process model

     Creates a new Appian Process Model design object using the simplified schema.

    **Implementation**: Backed by ProcessModelHandler.createProcessModel()

    **BREAKING CHANGE (v1.0.64)**: This endpoint now uses a simplified schema:
    - Connections are integer arrays (node IDs) instead of Connection objects
    - Variable types are strings (TEXT, INTEGER, etc.) instead of Appian type IDs
    - Node configurations are inline instead of ActivityClass parameters
    - GuiIds are automatically generated starting from 1000

    **Note**: The appianId is server-generated and cannot be specified in the request.
    A process model is always created INSIDE an application: appUuid is required, and the
    create both places the model in parentFolderUuid and adds it to that application. There
    is no need for a second call to the application objects endpoint.

    **Validation**:
    - Type must be "processModel"
    - Either process_model_name or name is required (not both)
    - Description is required (can be empty string)
    - parentFolderUuid is required (must be a Process Model Folder, not a regular folder — use
    listProcessModelFolders to find valid folders)
    - errorAlertGroupUuid is required
    - appUuid is required. A process model is the one design object that cannot be created outside an
    application, so this is not the other half of a parentFolderUuid-or-appUuid choice — both are
    required.
    - At least 2 nodes required (Start Event and End Event)
    - Node IDs must be unique
    - Connection targets must reference existing nodes
    - At least one End Event node required
    - Every node type must be in this site's node palette
    - The model must be publishable. The request runs Appian's own publish validation before saving and
    refuses with a 400 carrying Appian's reasons if it fails, so the rules above are not the whole list
    — any rule the Appian designer enforces is enforced here. Nothing is written when a request is
    refused.

    Args:
        body (CreateProcessModelRequest): Request body for creating a new process model.

            Nodes use activity class schema IDs (schemaId) as the `type` field.
            See `ProcessModelNodeInput` for the full node schema and supported types.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ProcessModel]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: CreateProcessModelRequest,
) -> Error | ProcessModel | None:
    """Create a new process model

     Creates a new Appian Process Model design object using the simplified schema.

    **Implementation**: Backed by ProcessModelHandler.createProcessModel()

    **BREAKING CHANGE (v1.0.64)**: This endpoint now uses a simplified schema:
    - Connections are integer arrays (node IDs) instead of Connection objects
    - Variable types are strings (TEXT, INTEGER, etc.) instead of Appian type IDs
    - Node configurations are inline instead of ActivityClass parameters
    - GuiIds are automatically generated starting from 1000

    **Note**: The appianId is server-generated and cannot be specified in the request.
    A process model is always created INSIDE an application: appUuid is required, and the
    create both places the model in parentFolderUuid and adds it to that application. There
    is no need for a second call to the application objects endpoint.

    **Validation**:
    - Type must be "processModel"
    - Either process_model_name or name is required (not both)
    - Description is required (can be empty string)
    - parentFolderUuid is required (must be a Process Model Folder, not a regular folder — use
    listProcessModelFolders to find valid folders)
    - errorAlertGroupUuid is required
    - appUuid is required. A process model is the one design object that cannot be created outside an
    application, so this is not the other half of a parentFolderUuid-or-appUuid choice — both are
    required.
    - At least 2 nodes required (Start Event and End Event)
    - Node IDs must be unique
    - Connection targets must reference existing nodes
    - At least one End Event node required
    - Every node type must be in this site's node palette
    - The model must be publishable. The request runs Appian's own publish validation before saving and
    refuses with a 400 carrying Appian's reasons if it fails, so the rules above are not the whole list
    — any rule the Appian designer enforces is enforced here. Nothing is written when a request is
    refused.

    Args:
        body (CreateProcessModelRequest): Request body for creating a new process model.

            Nodes use activity class schema IDs (schemaId) as the `type` field.
            See `ProcessModelNodeInput` for the full node schema and supported types.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ProcessModel
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CreateProcessModelRequest,
) -> Response[Error | ProcessModel]:
    """Create a new process model

     Creates a new Appian Process Model design object using the simplified schema.

    **Implementation**: Backed by ProcessModelHandler.createProcessModel()

    **BREAKING CHANGE (v1.0.64)**: This endpoint now uses a simplified schema:
    - Connections are integer arrays (node IDs) instead of Connection objects
    - Variable types are strings (TEXT, INTEGER, etc.) instead of Appian type IDs
    - Node configurations are inline instead of ActivityClass parameters
    - GuiIds are automatically generated starting from 1000

    **Note**: The appianId is server-generated and cannot be specified in the request.
    A process model is always created INSIDE an application: appUuid is required, and the
    create both places the model in parentFolderUuid and adds it to that application. There
    is no need for a second call to the application objects endpoint.

    **Validation**:
    - Type must be "processModel"
    - Either process_model_name or name is required (not both)
    - Description is required (can be empty string)
    - parentFolderUuid is required (must be a Process Model Folder, not a regular folder — use
    listProcessModelFolders to find valid folders)
    - errorAlertGroupUuid is required
    - appUuid is required. A process model is the one design object that cannot be created outside an
    application, so this is not the other half of a parentFolderUuid-or-appUuid choice — both are
    required.
    - At least 2 nodes required (Start Event and End Event)
    - Node IDs must be unique
    - Connection targets must reference existing nodes
    - At least one End Event node required
    - Every node type must be in this site's node palette
    - The model must be publishable. The request runs Appian's own publish validation before saving and
    refuses with a 400 carrying Appian's reasons if it fails, so the rules above are not the whole list
    — any rule the Appian designer enforces is enforced here. Nothing is written when a request is
    refused.

    Args:
        body (CreateProcessModelRequest): Request body for creating a new process model.

            Nodes use activity class schema IDs (schemaId) as the `type` field.
            See `ProcessModelNodeInput` for the full node schema and supported types.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ProcessModel]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: CreateProcessModelRequest,
) -> Error | ProcessModel | None:
    """Create a new process model

     Creates a new Appian Process Model design object using the simplified schema.

    **Implementation**: Backed by ProcessModelHandler.createProcessModel()

    **BREAKING CHANGE (v1.0.64)**: This endpoint now uses a simplified schema:
    - Connections are integer arrays (node IDs) instead of Connection objects
    - Variable types are strings (TEXT, INTEGER, etc.) instead of Appian type IDs
    - Node configurations are inline instead of ActivityClass parameters
    - GuiIds are automatically generated starting from 1000

    **Note**: The appianId is server-generated and cannot be specified in the request.
    A process model is always created INSIDE an application: appUuid is required, and the
    create both places the model in parentFolderUuid and adds it to that application. There
    is no need for a second call to the application objects endpoint.

    **Validation**:
    - Type must be "processModel"
    - Either process_model_name or name is required (not both)
    - Description is required (can be empty string)
    - parentFolderUuid is required (must be a Process Model Folder, not a regular folder — use
    listProcessModelFolders to find valid folders)
    - errorAlertGroupUuid is required
    - appUuid is required. A process model is the one design object that cannot be created outside an
    application, so this is not the other half of a parentFolderUuid-or-appUuid choice — both are
    required.
    - At least 2 nodes required (Start Event and End Event)
    - Node IDs must be unique
    - Connection targets must reference existing nodes
    - At least one End Event node required
    - Every node type must be in this site's node palette
    - The model must be publishable. The request runs Appian's own publish validation before saving and
    refuses with a 400 carrying Appian's reasons if it fails, so the rules above are not the whole list
    — any rule the Appian designer enforces is enforced here. Nothing is written when a request is
    refused.

    Args:
        body (CreateProcessModelRequest): Request body for creating a new process model.

            Nodes use activity class schema IDs (schemaId) as the `type` field.
            See `ProcessModelNodeInput` for the full node schema and supported types.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ProcessModel
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
