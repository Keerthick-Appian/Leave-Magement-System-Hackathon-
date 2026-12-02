from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.deployment_open_request import DeploymentOpenRequest
from ...models.deployment_open_response import DeploymentOpenResponse
from ...models.error import Error
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: DeploymentOpenRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_appian_api_version, Unset):
        headers["X-Appian-Api-Version"] = x_appian_api_version

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/deployments",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> DeploymentOpenResponse | Error | None:
    if response.status_code == 201:
        response_201 = DeploymentOpenResponse.from_dict(response.json())

        return response_201

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())

        return response_403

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
) -> Response[DeploymentOpenResponse | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: DeploymentOpenRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[DeploymentOpenResponse | Error]:
    """Open a deployment record for a merge

     Opens an `IN_PROGRESS` deployment record for a merge that is about to run, creates (or finds) the
    branch's deployment package, and writes the opening of the deployment log document. Call this
    **before** writing any object, then `POST /deployments/{uuid}/complete` after the batch finishes.

    Two calls rather than one because a merge can die in the middle: the row exists from the moment the
    batch starts, so a crash still leaves a record saying what was attempted and by whom, rather than
    nothing at all.

    **The log document exists from this call**, holding a header that names the mechanism, the branch
    and `description`, and saying that a log ending there is a merge that never finished. The object
    list is appended by the completion call. Written this early because Appian's own deployment details
    view downloads a deployment's log document without checking whether there is one, so a row with no
    log answers its whole page with a 500 — and that row is exactly what a crashed merge leaves behind.
    `logDocumentId` on `GET /deployments/{uuid}` is therefore populated before completion.

    The package is named after the branch and reused across merges of the same branch — one package per
    save would put a row in the application's Packages tab for every save.

    **This record is not an import.** Its name, description and log document all say which mechanism
    wrote the objects, and that they were written one at a time through the design API. Nothing on these
    three routes creates or modifies a design object.

    The one thing that goes the other way is the patch package. At completion the objects that reached
    the site are *exported* into a real IX patch zip and `patchFileDoc` names it, so the download
    Appian's deployment details view offers leads to a package that exists and can be re-imported
    elsewhere — and that view's object grid, which is gated on that field, has something to show.
    Exported after the fact, never imported from, and the log says so in as many words. A merge that
    wrote nothing is exported not at all.

    **Implementation**: Backed by DeploymentHandler.openDeployment(). The deployment row is written with
    escalated privileges (any designer who can write the objects can record having written them); the
    package is not, so the package's last editor is the caller.

    Args:
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (DeploymentOpenRequest): Opens a deployment record for a merge that is about to run.

            Only the application and the branch are needed. The name, the description and the log
            document's name are all derived from the branch, so that a reader of the history can tell
            what a row is without opening it.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeploymentOpenResponse | Error]
    """

    kwargs = _get_kwargs(
        body=body,
        x_appian_api_version=x_appian_api_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: DeploymentOpenRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> DeploymentOpenResponse | Error | None:
    """Open a deployment record for a merge

     Opens an `IN_PROGRESS` deployment record for a merge that is about to run, creates (or finds) the
    branch's deployment package, and writes the opening of the deployment log document. Call this
    **before** writing any object, then `POST /deployments/{uuid}/complete` after the batch finishes.

    Two calls rather than one because a merge can die in the middle: the row exists from the moment the
    batch starts, so a crash still leaves a record saying what was attempted and by whom, rather than
    nothing at all.

    **The log document exists from this call**, holding a header that names the mechanism, the branch
    and `description`, and saying that a log ending there is a merge that never finished. The object
    list is appended by the completion call. Written this early because Appian's own deployment details
    view downloads a deployment's log document without checking whether there is one, so a row with no
    log answers its whole page with a 500 — and that row is exactly what a crashed merge leaves behind.
    `logDocumentId` on `GET /deployments/{uuid}` is therefore populated before completion.

    The package is named after the branch and reused across merges of the same branch — one package per
    save would put a row in the application's Packages tab for every save.

    **This record is not an import.** Its name, description and log document all say which mechanism
    wrote the objects, and that they were written one at a time through the design API. Nothing on these
    three routes creates or modifies a design object.

    The one thing that goes the other way is the patch package. At completion the objects that reached
    the site are *exported* into a real IX patch zip and `patchFileDoc` names it, so the download
    Appian's deployment details view offers leads to a package that exists and can be re-imported
    elsewhere — and that view's object grid, which is gated on that field, has something to show.
    Exported after the fact, never imported from, and the log says so in as many words. A merge that
    wrote nothing is exported not at all.

    **Implementation**: Backed by DeploymentHandler.openDeployment(). The deployment row is written with
    escalated privileges (any designer who can write the objects can record having written them); the
    package is not, so the package's last editor is the caller.

    Args:
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (DeploymentOpenRequest): Opens a deployment record for a merge that is about to run.

            Only the application and the branch are needed. The name, the description and the log
            document's name are all derived from the branch, so that a reader of the history can tell
            what a row is without opening it.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeploymentOpenResponse | Error
    """

    return sync_detailed(
        client=client,
        body=body,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: DeploymentOpenRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[DeploymentOpenResponse | Error]:
    """Open a deployment record for a merge

     Opens an `IN_PROGRESS` deployment record for a merge that is about to run, creates (or finds) the
    branch's deployment package, and writes the opening of the deployment log document. Call this
    **before** writing any object, then `POST /deployments/{uuid}/complete` after the batch finishes.

    Two calls rather than one because a merge can die in the middle: the row exists from the moment the
    batch starts, so a crash still leaves a record saying what was attempted and by whom, rather than
    nothing at all.

    **The log document exists from this call**, holding a header that names the mechanism, the branch
    and `description`, and saying that a log ending there is a merge that never finished. The object
    list is appended by the completion call. Written this early because Appian's own deployment details
    view downloads a deployment's log document without checking whether there is one, so a row with no
    log answers its whole page with a 500 — and that row is exactly what a crashed merge leaves behind.
    `logDocumentId` on `GET /deployments/{uuid}` is therefore populated before completion.

    The package is named after the branch and reused across merges of the same branch — one package per
    save would put a row in the application's Packages tab for every save.

    **This record is not an import.** Its name, description and log document all say which mechanism
    wrote the objects, and that they were written one at a time through the design API. Nothing on these
    three routes creates or modifies a design object.

    The one thing that goes the other way is the patch package. At completion the objects that reached
    the site are *exported* into a real IX patch zip and `patchFileDoc` names it, so the download
    Appian's deployment details view offers leads to a package that exists and can be re-imported
    elsewhere — and that view's object grid, which is gated on that field, has something to show.
    Exported after the fact, never imported from, and the log says so in as many words. A merge that
    wrote nothing is exported not at all.

    **Implementation**: Backed by DeploymentHandler.openDeployment(). The deployment row is written with
    escalated privileges (any designer who can write the objects can record having written them); the
    package is not, so the package's last editor is the caller.

    Args:
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (DeploymentOpenRequest): Opens a deployment record for a merge that is about to run.

            Only the application and the branch are needed. The name, the description and the log
            document's name are all derived from the branch, so that a reader of the history can tell
            what a row is without opening it.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeploymentOpenResponse | Error]
    """

    kwargs = _get_kwargs(
        body=body,
        x_appian_api_version=x_appian_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: DeploymentOpenRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> DeploymentOpenResponse | Error | None:
    """Open a deployment record for a merge

     Opens an `IN_PROGRESS` deployment record for a merge that is about to run, creates (or finds) the
    branch's deployment package, and writes the opening of the deployment log document. Call this
    **before** writing any object, then `POST /deployments/{uuid}/complete` after the batch finishes.

    Two calls rather than one because a merge can die in the middle: the row exists from the moment the
    batch starts, so a crash still leaves a record saying what was attempted and by whom, rather than
    nothing at all.

    **The log document exists from this call**, holding a header that names the mechanism, the branch
    and `description`, and saying that a log ending there is a merge that never finished. The object
    list is appended by the completion call. Written this early because Appian's own deployment details
    view downloads a deployment's log document without checking whether there is one, so a row with no
    log answers its whole page with a 500 — and that row is exactly what a crashed merge leaves behind.
    `logDocumentId` on `GET /deployments/{uuid}` is therefore populated before completion.

    The package is named after the branch and reused across merges of the same branch — one package per
    save would put a row in the application's Packages tab for every save.

    **This record is not an import.** Its name, description and log document all say which mechanism
    wrote the objects, and that they were written one at a time through the design API. Nothing on these
    three routes creates or modifies a design object.

    The one thing that goes the other way is the patch package. At completion the objects that reached
    the site are *exported* into a real IX patch zip and `patchFileDoc` names it, so the download
    Appian's deployment details view offers leads to a package that exists and can be re-imported
    elsewhere — and that view's object grid, which is gated on that field, has something to show.
    Exported after the fact, never imported from, and the log says so in as many words. A merge that
    wrote nothing is exported not at all.

    **Implementation**: Backed by DeploymentHandler.openDeployment(). The deployment row is written with
    escalated privileges (any designer who can write the objects can record having written them); the
    package is not, so the package's last editor is the caller.

    Args:
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (DeploymentOpenRequest): Opens a deployment record for a merge that is about to run.

            Only the application and the branch are needed. The name, the description and the log
            document's name are all derived from the branch, so that a reader of the history can tell
            what a row is without opening it.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeploymentOpenResponse | Error
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
