from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.deployment_complete_request import DeploymentCompleteRequest
from ...models.deployment_complete_response import DeploymentCompleteResponse
from ...models.error import Error
from ...types import UNSET, Response, Unset


def _get_kwargs(
    uuid: str,
    *,
    body: DeploymentCompleteRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_appian_api_version, Unset):
        headers["X-Appian-Api-Version"] = x_appian_api_version

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/deployments/{uuid}/complete".format(
            uuid=quote(str(uuid), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> DeploymentCompleteResponse | Error | None:
    if response.status_code == 200:
        response_200 = DeploymentCompleteResponse.from_dict(response.json())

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

    if response.status_code == 409:
        response_409 = Error.from_dict(response.json())

        return response_409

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
) -> Response[DeploymentCompleteResponse | Error]:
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
    body: DeploymentCompleteRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[DeploymentCompleteResponse | Error]:
    """Complete a deployment record

     Closes a deployment record opened by `POST /deployments`: appends the object list to the log
    document that call created, fills the branch's package, and sets the terminal status. Call it once,
    after the merge's writes have finished — including when they finished badly.

    `logDocumentId` is the document the row was opened with, unchanged, so the id a reader already
    followed keeps working. A row opened by a client too old to have written a log — or one whose
    opening failed — has the whole log created here instead, and then the id is new.

    **The status is derived from the objects' own outcomes, not from `outcome`.** The outcomes that mean
    an object reached the site are exactly `created`, `merged`, `unchanged` and `deleted`; anything else
    — including a word a newer client invents — is read as not written, because reading an unknown
    outcome as success would put an object in the package that may never have been written. Given that
    split: something written and nothing failed is `COMPLETED`; something written and something failed
    (or `outcome` is `error`) is `COMPLETED_WITH_IMPORT_ERRORS`; nothing written is `FAILED`, except a
    merge that had nothing to do at all, which is `COMPLETED`.

    **Only the objects that reached the site join the package.** One that failed to write was never
    touched there, and a package listing it would say the branch changed something it did not.
    `packageObjectsAdded` reports how many of this merge's successful objects the package lists as a
    result of this call — a re-merge of the same branch re-adding an object the package already holds is
    a no-op, so it counts what the package holds rather than rows inserted.

    **The log document's object list is generated here from `objects`, not taken from the client**, so
    the log and the package cannot describe different merges. `log` in the request is only a preamble,
    placed above the list. The branch name is read from the row opened earlier rather than resent, so a
    merge cannot claim at completion to have come from a different branch than the one it opened
    against.

    An object that cannot be filed in the package — no UUID, an object type this plugin does not
    recognise, or a type a package cannot hold — is reported in `skipped` and costs that object its
    package row and nothing more. The objects are already written by the time this runs, so bookkeeping
    trouble must never read as a failed merge.

    **Implementation**: Backed by DeploymentHandler.completeDeployment(). Requires EDITOR on the
    deployment. The log document is written with escalated privileges because it lands in a system
    folder an ordinary designer cannot write.

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (DeploymentCompleteRequest): The result of a merge, closing the record opened by POST
            /deployments.

            The branch name is not repeated here: it is read from the row already opened, so a merge
            cannot claim at completion to have come from a different branch than the one it opened
            against.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeploymentCompleteResponse | Error]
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
    body: DeploymentCompleteRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> DeploymentCompleteResponse | Error | None:
    """Complete a deployment record

     Closes a deployment record opened by `POST /deployments`: appends the object list to the log
    document that call created, fills the branch's package, and sets the terminal status. Call it once,
    after the merge's writes have finished — including when they finished badly.

    `logDocumentId` is the document the row was opened with, unchanged, so the id a reader already
    followed keeps working. A row opened by a client too old to have written a log — or one whose
    opening failed — has the whole log created here instead, and then the id is new.

    **The status is derived from the objects' own outcomes, not from `outcome`.** The outcomes that mean
    an object reached the site are exactly `created`, `merged`, `unchanged` and `deleted`; anything else
    — including a word a newer client invents — is read as not written, because reading an unknown
    outcome as success would put an object in the package that may never have been written. Given that
    split: something written and nothing failed is `COMPLETED`; something written and something failed
    (or `outcome` is `error`) is `COMPLETED_WITH_IMPORT_ERRORS`; nothing written is `FAILED`, except a
    merge that had nothing to do at all, which is `COMPLETED`.

    **Only the objects that reached the site join the package.** One that failed to write was never
    touched there, and a package listing it would say the branch changed something it did not.
    `packageObjectsAdded` reports how many of this merge's successful objects the package lists as a
    result of this call — a re-merge of the same branch re-adding an object the package already holds is
    a no-op, so it counts what the package holds rather than rows inserted.

    **The log document's object list is generated here from `objects`, not taken from the client**, so
    the log and the package cannot describe different merges. `log` in the request is only a preamble,
    placed above the list. The branch name is read from the row opened earlier rather than resent, so a
    merge cannot claim at completion to have come from a different branch than the one it opened
    against.

    An object that cannot be filed in the package — no UUID, an object type this plugin does not
    recognise, or a type a package cannot hold — is reported in `skipped` and costs that object its
    package row and nothing more. The objects are already written by the time this runs, so bookkeeping
    trouble must never read as a failed merge.

    **Implementation**: Backed by DeploymentHandler.completeDeployment(). Requires EDITOR on the
    deployment. The log document is written with escalated privileges because it lands in a system
    folder an ordinary designer cannot write.

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (DeploymentCompleteRequest): The result of a merge, closing the record opened by POST
            /deployments.

            The branch name is not repeated here: it is read from the row already opened, so a merge
            cannot claim at completion to have come from a different branch than the one it opened
            against.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeploymentCompleteResponse | Error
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
    body: DeploymentCompleteRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[DeploymentCompleteResponse | Error]:
    """Complete a deployment record

     Closes a deployment record opened by `POST /deployments`: appends the object list to the log
    document that call created, fills the branch's package, and sets the terminal status. Call it once,
    after the merge's writes have finished — including when they finished badly.

    `logDocumentId` is the document the row was opened with, unchanged, so the id a reader already
    followed keeps working. A row opened by a client too old to have written a log — or one whose
    opening failed — has the whole log created here instead, and then the id is new.

    **The status is derived from the objects' own outcomes, not from `outcome`.** The outcomes that mean
    an object reached the site are exactly `created`, `merged`, `unchanged` and `deleted`; anything else
    — including a word a newer client invents — is read as not written, because reading an unknown
    outcome as success would put an object in the package that may never have been written. Given that
    split: something written and nothing failed is `COMPLETED`; something written and something failed
    (or `outcome` is `error`) is `COMPLETED_WITH_IMPORT_ERRORS`; nothing written is `FAILED`, except a
    merge that had nothing to do at all, which is `COMPLETED`.

    **Only the objects that reached the site join the package.** One that failed to write was never
    touched there, and a package listing it would say the branch changed something it did not.
    `packageObjectsAdded` reports how many of this merge's successful objects the package lists as a
    result of this call — a re-merge of the same branch re-adding an object the package already holds is
    a no-op, so it counts what the package holds rather than rows inserted.

    **The log document's object list is generated here from `objects`, not taken from the client**, so
    the log and the package cannot describe different merges. `log` in the request is only a preamble,
    placed above the list. The branch name is read from the row opened earlier rather than resent, so a
    merge cannot claim at completion to have come from a different branch than the one it opened
    against.

    An object that cannot be filed in the package — no UUID, an object type this plugin does not
    recognise, or a type a package cannot hold — is reported in `skipped` and costs that object its
    package row and nothing more. The objects are already written by the time this runs, so bookkeeping
    trouble must never read as a failed merge.

    **Implementation**: Backed by DeploymentHandler.completeDeployment(). Requires EDITOR on the
    deployment. The log document is written with escalated privileges because it lands in a system
    folder an ordinary designer cannot write.

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (DeploymentCompleteRequest): The result of a merge, closing the record opened by POST
            /deployments.

            The branch name is not repeated here: it is read from the row already opened, so a merge
            cannot claim at completion to have come from a different branch than the one it opened
            against.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeploymentCompleteResponse | Error]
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
    body: DeploymentCompleteRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> DeploymentCompleteResponse | Error | None:
    """Complete a deployment record

     Closes a deployment record opened by `POST /deployments`: appends the object list to the log
    document that call created, fills the branch's package, and sets the terminal status. Call it once,
    after the merge's writes have finished — including when they finished badly.

    `logDocumentId` is the document the row was opened with, unchanged, so the id a reader already
    followed keeps working. A row opened by a client too old to have written a log — or one whose
    opening failed — has the whole log created here instead, and then the id is new.

    **The status is derived from the objects' own outcomes, not from `outcome`.** The outcomes that mean
    an object reached the site are exactly `created`, `merged`, `unchanged` and `deleted`; anything else
    — including a word a newer client invents — is read as not written, because reading an unknown
    outcome as success would put an object in the package that may never have been written. Given that
    split: something written and nothing failed is `COMPLETED`; something written and something failed
    (or `outcome` is `error`) is `COMPLETED_WITH_IMPORT_ERRORS`; nothing written is `FAILED`, except a
    merge that had nothing to do at all, which is `COMPLETED`.

    **Only the objects that reached the site join the package.** One that failed to write was never
    touched there, and a package listing it would say the branch changed something it did not.
    `packageObjectsAdded` reports how many of this merge's successful objects the package lists as a
    result of this call — a re-merge of the same branch re-adding an object the package already holds is
    a no-op, so it counts what the package holds rather than rows inserted.

    **The log document's object list is generated here from `objects`, not taken from the client**, so
    the log and the package cannot describe different merges. `log` in the request is only a preamble,
    placed above the list. The branch name is read from the row opened earlier rather than resent, so a
    merge cannot claim at completion to have come from a different branch than the one it opened
    against.

    An object that cannot be filed in the package — no UUID, an object type this plugin does not
    recognise, or a type a package cannot hold — is reported in `skipped` and costs that object its
    package row and nothing more. The objects are already written by the time this runs, so bookkeeping
    trouble must never read as a failed merge.

    **Implementation**: Backed by DeploymentHandler.completeDeployment(). Requires EDITOR on the
    deployment. The log document is written with escalated privileges because it lands in a system
    folder an ordinary designer cannot write.

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (DeploymentCompleteRequest): The result of a merge, closing the record opened by POST
            /deployments.

            The branch name is not repeated here: it is read from the row already opened, so a merge
            cannot claim at completion to have come from a different branch than the one it opened
            against.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeploymentCompleteResponse | Error
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            client=client,
            body=body,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
