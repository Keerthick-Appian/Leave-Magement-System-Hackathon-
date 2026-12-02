from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.object_version_history_request import ObjectVersionHistoryRequest
from ...models.object_version_history_response import ObjectVersionHistoryResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: ObjectVersionHistoryRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_appian_api_version, Unset):
        headers["X-Appian-Api-Version"] = x_appian_api_version

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/objects/versions",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | ObjectVersionHistoryResponse | None:
    if response.status_code == 200:
        response_200 = ObjectVersionHistoryResponse.from_dict(response.json())

        return response_200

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
) -> Response[Error | ObjectVersionHistoryResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ObjectVersionHistoryRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | ObjectVersionHistoryResponse]:
    """Get version-comparison tokens for changed objects

     Returns each object's current version UUID, its recorded version history, and its diff hash — the
    values Appian's own conflict detection compares. Up to 100 UUIDs per request.

    **Ask only about objects that changed.** Unlike the manifest and batch endpoints, this one is not
    meant to be called for every object. Diff the manifest against your baseline to find the objects
    whose `versionId` moved, then ask about those. The cap is 100 rather than 500 because content
    history costs one engine call per object, and because a client asking about hundreds is diffing
    wrong.

    **Why the manifest's versionId is not enough.** `versionId` answers "did this change?" — it is a
    per-backend counter that moves on every save. It cannot answer "did it change on *both* sides",
    because a counter carries no lineage: seeing `7` where you stored `5` says nothing about whether
    your `5` is an ancestor of `7` or a divergent branch. Appian answers that from version UUIDs: equal
    `versionUuid` means the same object; otherwise if the other side's `versionUuid` appears in this
    side's `history` then this side is strictly ahead and the change is a fast-forward; if it appears in
    neither history the two have diverged, which is a conflict.

    **`history` is export lineage, not save history.** A row is recorded when an object is *exported*,
    not when it is saved. A save mints a new `versionUuid` but appends nothing. So on an application
    only ever edited in the designer, histories are short or empty and every changed object presents as
    diverged — the fast-forward case is unreachable because there is no lineage to search. Do not read
    an empty `history` as "no prior versions"; read it as "no export has recorded a lineage for this
    object".

    **Prefer `diffHash` when there is no lineage.** Appian's improved conflict detection uses the diff
    hash to *overrule* a divergent history: equal hashes mean the objects are equivalent in content
    whatever their version UUIDs suggest, downgrading a conflict to a benign new-version. For a client
    whose objects were never exported it is the more reliable of the two signals, and it costs one
    search-index call for the whole request.

    Appian only computes this hash for expression rules, interfaces and decisions, so it is permanently
    absent on every other type — plan to fall back to `versionUuid` and `history` there rather than
    treating the hash as generally available. It can also be absent on a supported type the indexer has
    not covered. Absence means "unknown", never "different".

    **Everything here is read-only.** Each backend pairs a reader with a writer for this data, and the
    writers assign a version UUID and merge history as a side effect of being called — checking for
    conflicts would create them. Only the read-only siblings are used.

    Args:
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (ObjectVersionHistoryRequest): The UUIDs of objects a manifest diff flagged as
            changed.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ObjectVersionHistoryResponse]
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
    body: ObjectVersionHistoryRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | ObjectVersionHistoryResponse | None:
    """Get version-comparison tokens for changed objects

     Returns each object's current version UUID, its recorded version history, and its diff hash — the
    values Appian's own conflict detection compares. Up to 100 UUIDs per request.

    **Ask only about objects that changed.** Unlike the manifest and batch endpoints, this one is not
    meant to be called for every object. Diff the manifest against your baseline to find the objects
    whose `versionId` moved, then ask about those. The cap is 100 rather than 500 because content
    history costs one engine call per object, and because a client asking about hundreds is diffing
    wrong.

    **Why the manifest's versionId is not enough.** `versionId` answers "did this change?" — it is a
    per-backend counter that moves on every save. It cannot answer "did it change on *both* sides",
    because a counter carries no lineage: seeing `7` where you stored `5` says nothing about whether
    your `5` is an ancestor of `7` or a divergent branch. Appian answers that from version UUIDs: equal
    `versionUuid` means the same object; otherwise if the other side's `versionUuid` appears in this
    side's `history` then this side is strictly ahead and the change is a fast-forward; if it appears in
    neither history the two have diverged, which is a conflict.

    **`history` is export lineage, not save history.** A row is recorded when an object is *exported*,
    not when it is saved. A save mints a new `versionUuid` but appends nothing. So on an application
    only ever edited in the designer, histories are short or empty and every changed object presents as
    diverged — the fast-forward case is unreachable because there is no lineage to search. Do not read
    an empty `history` as "no prior versions"; read it as "no export has recorded a lineage for this
    object".

    **Prefer `diffHash` when there is no lineage.** Appian's improved conflict detection uses the diff
    hash to *overrule* a divergent history: equal hashes mean the objects are equivalent in content
    whatever their version UUIDs suggest, downgrading a conflict to a benign new-version. For a client
    whose objects were never exported it is the more reliable of the two signals, and it costs one
    search-index call for the whole request.

    Appian only computes this hash for expression rules, interfaces and decisions, so it is permanently
    absent on every other type — plan to fall back to `versionUuid` and `history` there rather than
    treating the hash as generally available. It can also be absent on a supported type the indexer has
    not covered. Absence means "unknown", never "different".

    **Everything here is read-only.** Each backend pairs a reader with a writer for this data, and the
    writers assign a version UUID and merge history as a side effect of being called — checking for
    conflicts would create them. Only the read-only siblings are used.

    Args:
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (ObjectVersionHistoryRequest): The UUIDs of objects a manifest diff flagged as
            changed.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ObjectVersionHistoryResponse
    """

    return sync_detailed(
        client=client,
        body=body,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ObjectVersionHistoryRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | ObjectVersionHistoryResponse]:
    """Get version-comparison tokens for changed objects

     Returns each object's current version UUID, its recorded version history, and its diff hash — the
    values Appian's own conflict detection compares. Up to 100 UUIDs per request.

    **Ask only about objects that changed.** Unlike the manifest and batch endpoints, this one is not
    meant to be called for every object. Diff the manifest against your baseline to find the objects
    whose `versionId` moved, then ask about those. The cap is 100 rather than 500 because content
    history costs one engine call per object, and because a client asking about hundreds is diffing
    wrong.

    **Why the manifest's versionId is not enough.** `versionId` answers "did this change?" — it is a
    per-backend counter that moves on every save. It cannot answer "did it change on *both* sides",
    because a counter carries no lineage: seeing `7` where you stored `5` says nothing about whether
    your `5` is an ancestor of `7` or a divergent branch. Appian answers that from version UUIDs: equal
    `versionUuid` means the same object; otherwise if the other side's `versionUuid` appears in this
    side's `history` then this side is strictly ahead and the change is a fast-forward; if it appears in
    neither history the two have diverged, which is a conflict.

    **`history` is export lineage, not save history.** A row is recorded when an object is *exported*,
    not when it is saved. A save mints a new `versionUuid` but appends nothing. So on an application
    only ever edited in the designer, histories are short or empty and every changed object presents as
    diverged — the fast-forward case is unreachable because there is no lineage to search. Do not read
    an empty `history` as "no prior versions"; read it as "no export has recorded a lineage for this
    object".

    **Prefer `diffHash` when there is no lineage.** Appian's improved conflict detection uses the diff
    hash to *overrule* a divergent history: equal hashes mean the objects are equivalent in content
    whatever their version UUIDs suggest, downgrading a conflict to a benign new-version. For a client
    whose objects were never exported it is the more reliable of the two signals, and it costs one
    search-index call for the whole request.

    Appian only computes this hash for expression rules, interfaces and decisions, so it is permanently
    absent on every other type — plan to fall back to `versionUuid` and `history` there rather than
    treating the hash as generally available. It can also be absent on a supported type the indexer has
    not covered. Absence means "unknown", never "different".

    **Everything here is read-only.** Each backend pairs a reader with a writer for this data, and the
    writers assign a version UUID and merge history as a side effect of being called — checking for
    conflicts would create them. Only the read-only siblings are used.

    Args:
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (ObjectVersionHistoryRequest): The UUIDs of objects a manifest diff flagged as
            changed.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ObjectVersionHistoryResponse]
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
    body: ObjectVersionHistoryRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | ObjectVersionHistoryResponse | None:
    """Get version-comparison tokens for changed objects

     Returns each object's current version UUID, its recorded version history, and its diff hash — the
    values Appian's own conflict detection compares. Up to 100 UUIDs per request.

    **Ask only about objects that changed.** Unlike the manifest and batch endpoints, this one is not
    meant to be called for every object. Diff the manifest against your baseline to find the objects
    whose `versionId` moved, then ask about those. The cap is 100 rather than 500 because content
    history costs one engine call per object, and because a client asking about hundreds is diffing
    wrong.

    **Why the manifest's versionId is not enough.** `versionId` answers "did this change?" — it is a
    per-backend counter that moves on every save. It cannot answer "did it change on *both* sides",
    because a counter carries no lineage: seeing `7` where you stored `5` says nothing about whether
    your `5` is an ancestor of `7` or a divergent branch. Appian answers that from version UUIDs: equal
    `versionUuid` means the same object; otherwise if the other side's `versionUuid` appears in this
    side's `history` then this side is strictly ahead and the change is a fast-forward; if it appears in
    neither history the two have diverged, which is a conflict.

    **`history` is export lineage, not save history.** A row is recorded when an object is *exported*,
    not when it is saved. A save mints a new `versionUuid` but appends nothing. So on an application
    only ever edited in the designer, histories are short or empty and every changed object presents as
    diverged — the fast-forward case is unreachable because there is no lineage to search. Do not read
    an empty `history` as "no prior versions"; read it as "no export has recorded a lineage for this
    object".

    **Prefer `diffHash` when there is no lineage.** Appian's improved conflict detection uses the diff
    hash to *overrule* a divergent history: equal hashes mean the objects are equivalent in content
    whatever their version UUIDs suggest, downgrading a conflict to a benign new-version. For a client
    whose objects were never exported it is the more reliable of the two signals, and it costs one
    search-index call for the whole request.

    Appian only computes this hash for expression rules, interfaces and decisions, so it is permanently
    absent on every other type — plan to fall back to `versionUuid` and `history` there rather than
    treating the hash as generally available. It can also be absent on a supported type the indexer has
    not covered. Absence means "unknown", never "different".

    **Everything here is read-only.** Each backend pairs a reader with a writer for this data, and the
    writers assign a version UUID and merge history as a side effect of being called — checking for
    conflicts would create them. Only the read-only siblings are used.

    Args:
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (ObjectVersionHistoryRequest): The UUIDs of objects a manifest diff flagged as
            changed.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ObjectVersionHistoryResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
