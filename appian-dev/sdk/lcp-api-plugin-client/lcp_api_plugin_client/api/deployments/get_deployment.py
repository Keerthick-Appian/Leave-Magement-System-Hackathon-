from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.deployment_record import DeploymentRecord
from ...models.error import Error
from ...types import UNSET, Response, Unset


def _get_kwargs(
    uuid: str,
    *,
    x_appian_api_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_appian_api_version, Unset):
        headers["X-Appian-Api-Version"] = x_appian_api_version

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/deployments/{uuid}".format(
            uuid=quote(str(uuid), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> DeploymentRecord | Error | None:
    if response.status_code == 200:
        response_200 = DeploymentRecord.from_dict(response.json())

        return response_200

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())

        return response_404

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())

        return response_500

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[DeploymentRecord | Error]:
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
    x_appian_api_version: str | Unset = UNSET,
) -> Response[DeploymentRecord | Error]:
    """Get a deployment record

     Reads a deployment record back, **including the text of its log document**.

    The log text comes back on this route rather than as a link because the log is created with a
    numeric document id and no UUID, so `GET /documents/{uuid}/text` cannot reach it. For a record this
    API wrote, the log is the whole account of the merge: one line per object carrying its outcome, its
    type, its UUID and its name, in that order, with the name last so a name containing spaces survives
    a reader splitting on the first three columns.

    `patchFileDocId` names the patch package the merge's objects were *exported* into after they were
    written — nothing here was imported. `patchFileName` and `patchFileSizeBytes` are read from that
    document rather than inferred, so a caller can tell an id naming a real download from a dangling
    one. All three are null for a merge that wrote nothing.

    Works on an `IN_PROGRESS` record too, which is the crashed-merge case: a merge that died between the
    two POSTs leaves this row and nothing else, and it still reads.

    **Implementation**: Backed by DeploymentHandler.getDeployment(), which checks VIEWER on the
    deployment — the platform's own `get` performs no privilege check of its own.

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeploymentRecord | Error]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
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
    x_appian_api_version: str | Unset = UNSET,
) -> DeploymentRecord | Error | None:
    """Get a deployment record

     Reads a deployment record back, **including the text of its log document**.

    The log text comes back on this route rather than as a link because the log is created with a
    numeric document id and no UUID, so `GET /documents/{uuid}/text` cannot reach it. For a record this
    API wrote, the log is the whole account of the merge: one line per object carrying its outcome, its
    type, its UUID and its name, in that order, with the name last so a name containing spaces survives
    a reader splitting on the first three columns.

    `patchFileDocId` names the patch package the merge's objects were *exported* into after they were
    written — nothing here was imported. `patchFileName` and `patchFileSizeBytes` are read from that
    document rather than inferred, so a caller can tell an id naming a real download from a dangling
    one. All three are null for a merge that wrote nothing.

    Works on an `IN_PROGRESS` record too, which is the crashed-merge case: a merge that died between the
    two POSTs leaves this row and nothing else, and it still reads.

    **Implementation**: Backed by DeploymentHandler.getDeployment(), which checks VIEWER on the
    deployment — the platform's own `get` performs no privilege check of its own.

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeploymentRecord | Error
    """

    return sync_detailed(
        uuid=uuid,
        client=client,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    uuid: str,
    *,
    client: AuthenticatedClient | Client,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[DeploymentRecord | Error]:
    """Get a deployment record

     Reads a deployment record back, **including the text of its log document**.

    The log text comes back on this route rather than as a link because the log is created with a
    numeric document id and no UUID, so `GET /documents/{uuid}/text` cannot reach it. For a record this
    API wrote, the log is the whole account of the merge: one line per object carrying its outcome, its
    type, its UUID and its name, in that order, with the name last so a name containing spaces survives
    a reader splitting on the first three columns.

    `patchFileDocId` names the patch package the merge's objects were *exported* into after they were
    written — nothing here was imported. `patchFileName` and `patchFileSizeBytes` are read from that
    document rather than inferred, so a caller can tell an id naming a real download from a dangling
    one. All three are null for a merge that wrote nothing.

    Works on an `IN_PROGRESS` record too, which is the crashed-merge case: a merge that died between the
    two POSTs leaves this row and nothing else, and it still reads.

    **Implementation**: Backed by DeploymentHandler.getDeployment(), which checks VIEWER on the
    deployment — the platform's own `get` performs no privilege check of its own.

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeploymentRecord | Error]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        x_appian_api_version=x_appian_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    uuid: str,
    *,
    client: AuthenticatedClient | Client,
    x_appian_api_version: str | Unset = UNSET,
) -> DeploymentRecord | Error | None:
    """Get a deployment record

     Reads a deployment record back, **including the text of its log document**.

    The log text comes back on this route rather than as a link because the log is created with a
    numeric document id and no UUID, so `GET /documents/{uuid}/text` cannot reach it. For a record this
    API wrote, the log is the whole account of the merge: one line per object carrying its outcome, its
    type, its UUID and its name, in that order, with the name last so a name containing spaces survives
    a reader splitting on the first three columns.

    `patchFileDocId` names the patch package the merge's objects were *exported* into after they were
    written — nothing here was imported. `patchFileName` and `patchFileSizeBytes` are read from that
    document rather than inferred, so a caller can tell an id naming a real download from a dangling
    one. All three are null for a merge that wrote nothing.

    Works on an `IN_PROGRESS` record too, which is the crashed-merge case: a merge that died between the
    two POSTs leaves this row and nothing else, and it still reads.

    **Implementation**: Backed by DeploymentHandler.getDeployment(), which checks VIEWER on the
    deployment — the platform's own `get` performs no privilege check of its own.

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeploymentRecord | Error
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            client=client,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
