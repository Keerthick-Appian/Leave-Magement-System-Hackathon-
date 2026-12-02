from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.object_manifest import ObjectManifest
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
        "url": "/applications/{app_uuid}/manifest".format(
            app_uuid=quote(str(app_uuid), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | ObjectManifest | None:
    if response.status_code == 200:
        response_200 = ObjectManifest.from_dict(response.json())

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
) -> Response[Error | ObjectManifest]:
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
) -> Response[Error | ObjectManifest]:
    """List every object in an application with a change token

     Returns one `{uuid, objectType, name, versionId, modifiedAt}` entry for every object in the
    application that the caller can see, in a single request. This is the first half of the bulk-
    download pair; `POST /objects/batch` is the second.

    **Intended use.** Fetch the manifest once, then slice `items` into chunks of at most 500 UUIDs and
    post each chunk to `/objects/batch`. Because the client holds the whole list before it fetches the
    first body, it knows the exact progress denominator, can resume a partial download chunk by chunk,
    and can turn a full sync into an incremental one by diffing `versionId` against a stored baseline
    and fetching only the objects whose token changed.

    **Why this is not server-paged.** Paging a stream merged across Appian's independent backends is
    quadratic — page N costs O(N x pageSize) per engine, because each backend must be asked for `offset
    + limit` rows before the merge and slice. Offset paging over a live object set also skips and
    duplicates objects whenever anything is created or deleted mid-download, which is near-certain on an
    application that takes minutes to fetch. Returning the whole list avoids both. An entry is roughly
    100 bytes, so 10,000 objects is on the order of a megabyte.

    **Ordering** is by `(objectType, uuid)` — a stable total order, since `uuid` is the only field
    comparable across backends. A client that preserves manifest order produces chunks that fall largely
    within one backend, which is what lets `/objects/batch` use bulk engine calls.

    **Coverage.** Every `objectType` emitted is one `/objects/batch` can return a body for, so any entry
    can be posted back. Object kinds the plugin can enumerate but not return as a definition are
    therefore omitted: AI agents and robotic tasks are list-only in this plugin. AI skills are **not**
    in that list — they are listed here and `/objects/batch` renders one. Objects the caller cannot view
    are omitted rather than reported as errors — including groups, whose visibility this endpoint
    resolves per group so that it cannot list one the batch would refuse.

    **So are objects the application still lists and the site no longer holds.** Deleting an Appian
    object does not take its UUID out of its application's contents: the UUID is kept so that
    reimporting the object puts it back in the same application. That makes an application's contents a
    claim about what it *would* hold, so this endpoint asks the owning service about every UUID in it
    and omits the ones nothing answers for. Expect a manifest to be **shorter than `GET
    /applications/{appUuid}` reports** for an application that has had objects deleted, and expect that
    count to agree with the per-type list routes (`/applications/{appUuid}/ai-skills` and its siblings),
    which have always filtered the same way. Before this endpoint did, one application listed 59 record
    types and 59 AI skills where the site held 47 and 15, and a client that posted the manifest back got
    56 `not_found` items it could do nothing with.

    An object the caller may not read is not listed either, whatever its type: its uuid, type and
    version are what the caller was refused. A client should therefore read an object missing from the
    manifest as one to ask about, not as a deletion. One that exists and merely cannot be read for
    another reason — a transient backend failure, an accessor this platform lacks — is still listed,
    with the fields that read would have carried absent. There remains one case this cannot cover: an
    object deleted in the window between the manifest and the batch, which is reported as a failed item
    because a batch item carries no machine-readable "not found" code to tell it from a real error.

    **Every entry carries a `name`**, so a client can label what it is downloading before it has
    downloaded it — which matters most for the entries it will never get a body for, since a client that
    draws what an application contains has nothing else to put on one. It is the designer's name for the
    object, and it costs no extra request: every read this endpoint already makes for a change token or
    a timestamp yields the name as well. It is absent, never blank, when that read failed.

    **Every entry carries a `modifiedAt` except one kind.** It is `yyyy-MM-dd HH:mm:ss` in the server's
    local time, with `.SSS` when the backend's stamp has milliseconds, and no timezone offset in either
    form — one response can carry both precisions, so parse for both. The exception is `DATA_TYPE`,
    where the type engine records a creation time rather than a modification time. A record type and a
    site cost one extra read each for theirs, which is affordable because an application has tens of
    them rather than the thousands of content objects this endpoint reads in bulk; a portal's and a
    group's come off a bean it already fetches. A read that fails costs the timestamp and not the entry:
    `modifiedAt` comes back `null` and the object is still listed, because a client's download depends
    on the list being complete and only its display depends on the date. Use it for display and diff on
    `versionId` — two edits inside one stamp's resolution are one value.

    **Groups have no change token.** Their `versionId` is always `null`, and permanently: the
    personalization engine exposes no version id and no version UUID for a group, so there is nothing to
    report. Since `null` means "changed", an incremental sync re-fetches every group each time. That is
    cheap — a group rides in a batch like anything else, rather than costing one request each. Its
    `modifiedAt` is filled, though, and the two fields are independent: the engine does maintain a
    group's last-modified time — it is what the designer's own group list sorts by — and the bean this
    endpoint already reads to check visibility carries it.

    **A portal's change token is a UUID, not a number.** `versionId` on a `PORTAL` entry is the portal's
    rotating optimistic-concurrency token: it changes on every write, which is all an incremental sync
    needs, but it is not the coordinate `GET /objects/{uuid}/versions` and `?version=` use — those are
    positional integers. Compare it for equality against a stored baseline and nothing else. Listing a
    portal costs one read each, because the application bean names the UUIDs without saying which of
    them this caller may see, and an entry the batch would refuse is worse than an omission. That read
    is also where a portal's `modifiedAt` comes from, so the timestamp costs nothing once the entry is
    there. A portal's published state is not part of its entry or its body; read it from `GET
    /portals/{uuid}`'s `publish`, and change it through the publish endpoints.

    **A tempo report's change token is a UUID too, and it is the only one it has.** A `TEMPO_REPORT`
    entry's `versionId` is the report's `versionUuid`, which rotates on every write — so compare it for
    equality and nothing else. Unlike a portal there is no positional alternative anywhere: the platform
    stores no numbered history for a report, so `GET /objects/{uuid}/versions` refuses one and
    `?version=` has nothing to name. Listing a report costs one read each, for the same reason a portal
    does.

    **A task report is not listed.** A tempo report and a task report are one stored object told apart
    by a flag, but they are separate objects to an application and this API serves only the tempo half —
    so a task report is omitted rather than listed under an `objectType` whose body shape it would not
    match. A client syncing an application therefore never sees one, and a site page targeting one has
    no entry to resolve against.

    **Process HQ dashboards and reports are listed here and served by `/objects/batch`, and by nothing
    else.** There is no `GET /phq-dashboards/{uuid}` and no write route of any kind, so these two
    endpoints are the whole of their API surface — see `PhqDashboard` and `PhqReport` for the body.
    Their `versionId` is a UUID that rotates on every update, like a portal's and a tempo report's, and
    they have no numbered history either. Both cost one read each, for the reason a portal does: the
    application bean names the UUIDs without saying which of them this caller may see, and an entry the
    batch would refuse is worse than an omission.

    **A Data Fabric Insights site page has nothing to list.** It targets no object — the page carries
    its configuration inline, which is why its entry in a site's `pages` has an empty `targetUuid` — so
    its absence from the manifest is not a gap.

    **A data type's `uuid` is a qualified name, not a UUID.** A `DATA_TYPE` entry is addressed by
    `{namespace}LocalName` — the product's own identity for a custom data type — and is posted back to
    `/objects/batch` in that form like any other entry. A client that keys objects by the field is
    unaffected; one that validates the shape of a UUID, or builds a path segment out of one, is not.
    There is no single-object route taking a data type as a path segment for exactly that reason, so the
    batch is how a download reads one. The whole set costs one engine call, and a data type's
    `versionId` is its environment id, which changes when the type is republished. `modifiedAt` is
    `null`: the type engine records a creation time, not a modification time, so there is nothing to
    report that would mean what the field says.

    **All four kinds of folder are listed, under two object types.** A knowledge centre, a knowledge
    folder and a rules folder are Content objects, are listed as `FOLDER`, and cost the bulk sweep
    nothing. A process-model folder is not a Content object at all — it lives in the process design
    engine — so it is listed as **`PROCESS_MODEL_FOLDER`** and read one at a time, and its `versionId`
    is its last-modified time in milliseconds because a process-model folder carries no version of any
    kind. Compare that token for equality against a stored baseline; do not parse it or order by it.

    The split is by owning service, which is what decides everything a client can do with the entry: a
    `PROCESS_MODEL_FOLDER` has no version history, its roles are the process family's rather than
    Content's, and its numeric id comes from a different sequence than a Content object's. Read
    `folderType` on the batched body to tell the three `FOLDER` kinds apart from each other. The
    process-model folder is the one that matters most — an application gets exactly one when it is
    created, and it is the only folder a process model can be placed in, so a client that enumerates
    from this manifest and never receives it has no answer to where a new process model goes.

    **The application itself is one of the entries**, as `APPLICATION`. It costs this endpoint nothing
    (the bean is already resolved to answer at all) and saves the caller a request: post it back to
    `/objects/batch` and the application's name and description arrive with the objects, where they
    would otherwise take a separate `GET /applications/{appUuid}`. Its `modifiedAt` costs nothing
    either: an `Application` *is* a Content object — `getApplicationByUuid` resolves the current version
    of one — so the stamp is the content row's update time, read off the bean already in hand. Note that
    `GET /applications/{appUuid}` reports neither timestamp; this entry is where an application's
    modification time comes from.

    **An `APPLICATION` entry's `versionId` is always `null`, and the stamp is the token to use.** The
    platform does hold a content version id for an application, and it is not reported here because it
    does not move: every application save rewrites the current version in place, and only importing an
    application creates a new one. So the id stays at `1` while the name, description, prefix and
    contents all change. Since a client compares this field for equality to decide an object is
    unchanged, a constant would be worse than an absent one. Compare `modifiedAt` instead — it moves on
    a rename.

    **An AI skill's change token is its `modifiedAt`, from the service that owns it, in one request.**
    An AI skill is a remote design object: this site stores its UUID and its type and nothing temporal,
    so the stamp comes from a single bulk query to the owning service covering every skill in the
    application at once — not one request per skill, and not a read of any skill's configuration. That
    query is made only when the application holds at least one skill. If it cannot be made, or the
    service does not answer for a skill, that skill is listed with `modifiedAt` `null` rather than
    dropped: the list has to be complete, and `null` means "changed".

    **An `AI_SKILL` entry's `versionId` is `null` too, for a sharper version of the same reason.** The
    owning service keeps a `versionUuid` per skill, and reporting it was tried and withdrawn: it rotates
    only when that service considers the skill changed, and it decides that from a property map carrying
    neither the name nor the description. A write to either through `PUT /ai-skills/{uuid}` therefore
    leaves the `versionUuid` alone — so a client comparing it would rule an edited skill out as
    unchanged. The stamp does move for that write. Neither field is a version history handle: do not
    expect `GET /objects/{uuid}/versions` or `?version=` to accept anything for a skill, because a skill
    has no numbered history anywhere.

    The batched `APPLICATION` body carries the application's metadata only: **no list of the objects it
    contains.** This manifest is the answer to what an application holds, and a client writing the
    batched body to a file must not make whoever edits that file responsible for maintaining the
    contents. `GET /applications/{appUuid}` is where `defaultObjects` lives, and resolving it is why
    that route costs seconds on a large application while the batched form is free.

    Args:
        app_uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ObjectManifest]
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
) -> Error | ObjectManifest | None:
    """List every object in an application with a change token

     Returns one `{uuid, objectType, name, versionId, modifiedAt}` entry for every object in the
    application that the caller can see, in a single request. This is the first half of the bulk-
    download pair; `POST /objects/batch` is the second.

    **Intended use.** Fetch the manifest once, then slice `items` into chunks of at most 500 UUIDs and
    post each chunk to `/objects/batch`. Because the client holds the whole list before it fetches the
    first body, it knows the exact progress denominator, can resume a partial download chunk by chunk,
    and can turn a full sync into an incremental one by diffing `versionId` against a stored baseline
    and fetching only the objects whose token changed.

    **Why this is not server-paged.** Paging a stream merged across Appian's independent backends is
    quadratic — page N costs O(N x pageSize) per engine, because each backend must be asked for `offset
    + limit` rows before the merge and slice. Offset paging over a live object set also skips and
    duplicates objects whenever anything is created or deleted mid-download, which is near-certain on an
    application that takes minutes to fetch. Returning the whole list avoids both. An entry is roughly
    100 bytes, so 10,000 objects is on the order of a megabyte.

    **Ordering** is by `(objectType, uuid)` — a stable total order, since `uuid` is the only field
    comparable across backends. A client that preserves manifest order produces chunks that fall largely
    within one backend, which is what lets `/objects/batch` use bulk engine calls.

    **Coverage.** Every `objectType` emitted is one `/objects/batch` can return a body for, so any entry
    can be posted back. Object kinds the plugin can enumerate but not return as a definition are
    therefore omitted: AI agents and robotic tasks are list-only in this plugin. AI skills are **not**
    in that list — they are listed here and `/objects/batch` renders one. Objects the caller cannot view
    are omitted rather than reported as errors — including groups, whose visibility this endpoint
    resolves per group so that it cannot list one the batch would refuse.

    **So are objects the application still lists and the site no longer holds.** Deleting an Appian
    object does not take its UUID out of its application's contents: the UUID is kept so that
    reimporting the object puts it back in the same application. That makes an application's contents a
    claim about what it *would* hold, so this endpoint asks the owning service about every UUID in it
    and omits the ones nothing answers for. Expect a manifest to be **shorter than `GET
    /applications/{appUuid}` reports** for an application that has had objects deleted, and expect that
    count to agree with the per-type list routes (`/applications/{appUuid}/ai-skills` and its siblings),
    which have always filtered the same way. Before this endpoint did, one application listed 59 record
    types and 59 AI skills where the site held 47 and 15, and a client that posted the manifest back got
    56 `not_found` items it could do nothing with.

    An object the caller may not read is not listed either, whatever its type: its uuid, type and
    version are what the caller was refused. A client should therefore read an object missing from the
    manifest as one to ask about, not as a deletion. One that exists and merely cannot be read for
    another reason — a transient backend failure, an accessor this platform lacks — is still listed,
    with the fields that read would have carried absent. There remains one case this cannot cover: an
    object deleted in the window between the manifest and the batch, which is reported as a failed item
    because a batch item carries no machine-readable "not found" code to tell it from a real error.

    **Every entry carries a `name`**, so a client can label what it is downloading before it has
    downloaded it — which matters most for the entries it will never get a body for, since a client that
    draws what an application contains has nothing else to put on one. It is the designer's name for the
    object, and it costs no extra request: every read this endpoint already makes for a change token or
    a timestamp yields the name as well. It is absent, never blank, when that read failed.

    **Every entry carries a `modifiedAt` except one kind.** It is `yyyy-MM-dd HH:mm:ss` in the server's
    local time, with `.SSS` when the backend's stamp has milliseconds, and no timezone offset in either
    form — one response can carry both precisions, so parse for both. The exception is `DATA_TYPE`,
    where the type engine records a creation time rather than a modification time. A record type and a
    site cost one extra read each for theirs, which is affordable because an application has tens of
    them rather than the thousands of content objects this endpoint reads in bulk; a portal's and a
    group's come off a bean it already fetches. A read that fails costs the timestamp and not the entry:
    `modifiedAt` comes back `null` and the object is still listed, because a client's download depends
    on the list being complete and only its display depends on the date. Use it for display and diff on
    `versionId` — two edits inside one stamp's resolution are one value.

    **Groups have no change token.** Their `versionId` is always `null`, and permanently: the
    personalization engine exposes no version id and no version UUID for a group, so there is nothing to
    report. Since `null` means "changed", an incremental sync re-fetches every group each time. That is
    cheap — a group rides in a batch like anything else, rather than costing one request each. Its
    `modifiedAt` is filled, though, and the two fields are independent: the engine does maintain a
    group's last-modified time — it is what the designer's own group list sorts by — and the bean this
    endpoint already reads to check visibility carries it.

    **A portal's change token is a UUID, not a number.** `versionId` on a `PORTAL` entry is the portal's
    rotating optimistic-concurrency token: it changes on every write, which is all an incremental sync
    needs, but it is not the coordinate `GET /objects/{uuid}/versions` and `?version=` use — those are
    positional integers. Compare it for equality against a stored baseline and nothing else. Listing a
    portal costs one read each, because the application bean names the UUIDs without saying which of
    them this caller may see, and an entry the batch would refuse is worse than an omission. That read
    is also where a portal's `modifiedAt` comes from, so the timestamp costs nothing once the entry is
    there. A portal's published state is not part of its entry or its body; read it from `GET
    /portals/{uuid}`'s `publish`, and change it through the publish endpoints.

    **A tempo report's change token is a UUID too, and it is the only one it has.** A `TEMPO_REPORT`
    entry's `versionId` is the report's `versionUuid`, which rotates on every write — so compare it for
    equality and nothing else. Unlike a portal there is no positional alternative anywhere: the platform
    stores no numbered history for a report, so `GET /objects/{uuid}/versions` refuses one and
    `?version=` has nothing to name. Listing a report costs one read each, for the same reason a portal
    does.

    **A task report is not listed.** A tempo report and a task report are one stored object told apart
    by a flag, but they are separate objects to an application and this API serves only the tempo half —
    so a task report is omitted rather than listed under an `objectType` whose body shape it would not
    match. A client syncing an application therefore never sees one, and a site page targeting one has
    no entry to resolve against.

    **Process HQ dashboards and reports are listed here and served by `/objects/batch`, and by nothing
    else.** There is no `GET /phq-dashboards/{uuid}` and no write route of any kind, so these two
    endpoints are the whole of their API surface — see `PhqDashboard` and `PhqReport` for the body.
    Their `versionId` is a UUID that rotates on every update, like a portal's and a tempo report's, and
    they have no numbered history either. Both cost one read each, for the reason a portal does: the
    application bean names the UUIDs without saying which of them this caller may see, and an entry the
    batch would refuse is worse than an omission.

    **A Data Fabric Insights site page has nothing to list.** It targets no object — the page carries
    its configuration inline, which is why its entry in a site's `pages` has an empty `targetUuid` — so
    its absence from the manifest is not a gap.

    **A data type's `uuid` is a qualified name, not a UUID.** A `DATA_TYPE` entry is addressed by
    `{namespace}LocalName` — the product's own identity for a custom data type — and is posted back to
    `/objects/batch` in that form like any other entry. A client that keys objects by the field is
    unaffected; one that validates the shape of a UUID, or builds a path segment out of one, is not.
    There is no single-object route taking a data type as a path segment for exactly that reason, so the
    batch is how a download reads one. The whole set costs one engine call, and a data type's
    `versionId` is its environment id, which changes when the type is republished. `modifiedAt` is
    `null`: the type engine records a creation time, not a modification time, so there is nothing to
    report that would mean what the field says.

    **All four kinds of folder are listed, under two object types.** A knowledge centre, a knowledge
    folder and a rules folder are Content objects, are listed as `FOLDER`, and cost the bulk sweep
    nothing. A process-model folder is not a Content object at all — it lives in the process design
    engine — so it is listed as **`PROCESS_MODEL_FOLDER`** and read one at a time, and its `versionId`
    is its last-modified time in milliseconds because a process-model folder carries no version of any
    kind. Compare that token for equality against a stored baseline; do not parse it or order by it.

    The split is by owning service, which is what decides everything a client can do with the entry: a
    `PROCESS_MODEL_FOLDER` has no version history, its roles are the process family's rather than
    Content's, and its numeric id comes from a different sequence than a Content object's. Read
    `folderType` on the batched body to tell the three `FOLDER` kinds apart from each other. The
    process-model folder is the one that matters most — an application gets exactly one when it is
    created, and it is the only folder a process model can be placed in, so a client that enumerates
    from this manifest and never receives it has no answer to where a new process model goes.

    **The application itself is one of the entries**, as `APPLICATION`. It costs this endpoint nothing
    (the bean is already resolved to answer at all) and saves the caller a request: post it back to
    `/objects/batch` and the application's name and description arrive with the objects, where they
    would otherwise take a separate `GET /applications/{appUuid}`. Its `modifiedAt` costs nothing
    either: an `Application` *is* a Content object — `getApplicationByUuid` resolves the current version
    of one — so the stamp is the content row's update time, read off the bean already in hand. Note that
    `GET /applications/{appUuid}` reports neither timestamp; this entry is where an application's
    modification time comes from.

    **An `APPLICATION` entry's `versionId` is always `null`, and the stamp is the token to use.** The
    platform does hold a content version id for an application, and it is not reported here because it
    does not move: every application save rewrites the current version in place, and only importing an
    application creates a new one. So the id stays at `1` while the name, description, prefix and
    contents all change. Since a client compares this field for equality to decide an object is
    unchanged, a constant would be worse than an absent one. Compare `modifiedAt` instead — it moves on
    a rename.

    **An AI skill's change token is its `modifiedAt`, from the service that owns it, in one request.**
    An AI skill is a remote design object: this site stores its UUID and its type and nothing temporal,
    so the stamp comes from a single bulk query to the owning service covering every skill in the
    application at once — not one request per skill, and not a read of any skill's configuration. That
    query is made only when the application holds at least one skill. If it cannot be made, or the
    service does not answer for a skill, that skill is listed with `modifiedAt` `null` rather than
    dropped: the list has to be complete, and `null` means "changed".

    **An `AI_SKILL` entry's `versionId` is `null` too, for a sharper version of the same reason.** The
    owning service keeps a `versionUuid` per skill, and reporting it was tried and withdrawn: it rotates
    only when that service considers the skill changed, and it decides that from a property map carrying
    neither the name nor the description. A write to either through `PUT /ai-skills/{uuid}` therefore
    leaves the `versionUuid` alone — so a client comparing it would rule an edited skill out as
    unchanged. The stamp does move for that write. Neither field is a version history handle: do not
    expect `GET /objects/{uuid}/versions` or `?version=` to accept anything for a skill, because a skill
    has no numbered history anywhere.

    The batched `APPLICATION` body carries the application's metadata only: **no list of the objects it
    contains.** This manifest is the answer to what an application holds, and a client writing the
    batched body to a file must not make whoever edits that file responsible for maintaining the
    contents. `GET /applications/{appUuid}` is where `defaultObjects` lives, and resolving it is why
    that route costs seconds on a large application while the batched form is free.

    Args:
        app_uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ObjectManifest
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
) -> Response[Error | ObjectManifest]:
    """List every object in an application with a change token

     Returns one `{uuid, objectType, name, versionId, modifiedAt}` entry for every object in the
    application that the caller can see, in a single request. This is the first half of the bulk-
    download pair; `POST /objects/batch` is the second.

    **Intended use.** Fetch the manifest once, then slice `items` into chunks of at most 500 UUIDs and
    post each chunk to `/objects/batch`. Because the client holds the whole list before it fetches the
    first body, it knows the exact progress denominator, can resume a partial download chunk by chunk,
    and can turn a full sync into an incremental one by diffing `versionId` against a stored baseline
    and fetching only the objects whose token changed.

    **Why this is not server-paged.** Paging a stream merged across Appian's independent backends is
    quadratic — page N costs O(N x pageSize) per engine, because each backend must be asked for `offset
    + limit` rows before the merge and slice. Offset paging over a live object set also skips and
    duplicates objects whenever anything is created or deleted mid-download, which is near-certain on an
    application that takes minutes to fetch. Returning the whole list avoids both. An entry is roughly
    100 bytes, so 10,000 objects is on the order of a megabyte.

    **Ordering** is by `(objectType, uuid)` — a stable total order, since `uuid` is the only field
    comparable across backends. A client that preserves manifest order produces chunks that fall largely
    within one backend, which is what lets `/objects/batch` use bulk engine calls.

    **Coverage.** Every `objectType` emitted is one `/objects/batch` can return a body for, so any entry
    can be posted back. Object kinds the plugin can enumerate but not return as a definition are
    therefore omitted: AI agents and robotic tasks are list-only in this plugin. AI skills are **not**
    in that list — they are listed here and `/objects/batch` renders one. Objects the caller cannot view
    are omitted rather than reported as errors — including groups, whose visibility this endpoint
    resolves per group so that it cannot list one the batch would refuse.

    **So are objects the application still lists and the site no longer holds.** Deleting an Appian
    object does not take its UUID out of its application's contents: the UUID is kept so that
    reimporting the object puts it back in the same application. That makes an application's contents a
    claim about what it *would* hold, so this endpoint asks the owning service about every UUID in it
    and omits the ones nothing answers for. Expect a manifest to be **shorter than `GET
    /applications/{appUuid}` reports** for an application that has had objects deleted, and expect that
    count to agree with the per-type list routes (`/applications/{appUuid}/ai-skills` and its siblings),
    which have always filtered the same way. Before this endpoint did, one application listed 59 record
    types and 59 AI skills where the site held 47 and 15, and a client that posted the manifest back got
    56 `not_found` items it could do nothing with.

    An object the caller may not read is not listed either, whatever its type: its uuid, type and
    version are what the caller was refused. A client should therefore read an object missing from the
    manifest as one to ask about, not as a deletion. One that exists and merely cannot be read for
    another reason — a transient backend failure, an accessor this platform lacks — is still listed,
    with the fields that read would have carried absent. There remains one case this cannot cover: an
    object deleted in the window between the manifest and the batch, which is reported as a failed item
    because a batch item carries no machine-readable "not found" code to tell it from a real error.

    **Every entry carries a `name`**, so a client can label what it is downloading before it has
    downloaded it — which matters most for the entries it will never get a body for, since a client that
    draws what an application contains has nothing else to put on one. It is the designer's name for the
    object, and it costs no extra request: every read this endpoint already makes for a change token or
    a timestamp yields the name as well. It is absent, never blank, when that read failed.

    **Every entry carries a `modifiedAt` except one kind.** It is `yyyy-MM-dd HH:mm:ss` in the server's
    local time, with `.SSS` when the backend's stamp has milliseconds, and no timezone offset in either
    form — one response can carry both precisions, so parse for both. The exception is `DATA_TYPE`,
    where the type engine records a creation time rather than a modification time. A record type and a
    site cost one extra read each for theirs, which is affordable because an application has tens of
    them rather than the thousands of content objects this endpoint reads in bulk; a portal's and a
    group's come off a bean it already fetches. A read that fails costs the timestamp and not the entry:
    `modifiedAt` comes back `null` and the object is still listed, because a client's download depends
    on the list being complete and only its display depends on the date. Use it for display and diff on
    `versionId` — two edits inside one stamp's resolution are one value.

    **Groups have no change token.** Their `versionId` is always `null`, and permanently: the
    personalization engine exposes no version id and no version UUID for a group, so there is nothing to
    report. Since `null` means "changed", an incremental sync re-fetches every group each time. That is
    cheap — a group rides in a batch like anything else, rather than costing one request each. Its
    `modifiedAt` is filled, though, and the two fields are independent: the engine does maintain a
    group's last-modified time — it is what the designer's own group list sorts by — and the bean this
    endpoint already reads to check visibility carries it.

    **A portal's change token is a UUID, not a number.** `versionId` on a `PORTAL` entry is the portal's
    rotating optimistic-concurrency token: it changes on every write, which is all an incremental sync
    needs, but it is not the coordinate `GET /objects/{uuid}/versions` and `?version=` use — those are
    positional integers. Compare it for equality against a stored baseline and nothing else. Listing a
    portal costs one read each, because the application bean names the UUIDs without saying which of
    them this caller may see, and an entry the batch would refuse is worse than an omission. That read
    is also where a portal's `modifiedAt` comes from, so the timestamp costs nothing once the entry is
    there. A portal's published state is not part of its entry or its body; read it from `GET
    /portals/{uuid}`'s `publish`, and change it through the publish endpoints.

    **A tempo report's change token is a UUID too, and it is the only one it has.** A `TEMPO_REPORT`
    entry's `versionId` is the report's `versionUuid`, which rotates on every write — so compare it for
    equality and nothing else. Unlike a portal there is no positional alternative anywhere: the platform
    stores no numbered history for a report, so `GET /objects/{uuid}/versions` refuses one and
    `?version=` has nothing to name. Listing a report costs one read each, for the same reason a portal
    does.

    **A task report is not listed.** A tempo report and a task report are one stored object told apart
    by a flag, but they are separate objects to an application and this API serves only the tempo half —
    so a task report is omitted rather than listed under an `objectType` whose body shape it would not
    match. A client syncing an application therefore never sees one, and a site page targeting one has
    no entry to resolve against.

    **Process HQ dashboards and reports are listed here and served by `/objects/batch`, and by nothing
    else.** There is no `GET /phq-dashboards/{uuid}` and no write route of any kind, so these two
    endpoints are the whole of their API surface — see `PhqDashboard` and `PhqReport` for the body.
    Their `versionId` is a UUID that rotates on every update, like a portal's and a tempo report's, and
    they have no numbered history either. Both cost one read each, for the reason a portal does: the
    application bean names the UUIDs without saying which of them this caller may see, and an entry the
    batch would refuse is worse than an omission.

    **A Data Fabric Insights site page has nothing to list.** It targets no object — the page carries
    its configuration inline, which is why its entry in a site's `pages` has an empty `targetUuid` — so
    its absence from the manifest is not a gap.

    **A data type's `uuid` is a qualified name, not a UUID.** A `DATA_TYPE` entry is addressed by
    `{namespace}LocalName` — the product's own identity for a custom data type — and is posted back to
    `/objects/batch` in that form like any other entry. A client that keys objects by the field is
    unaffected; one that validates the shape of a UUID, or builds a path segment out of one, is not.
    There is no single-object route taking a data type as a path segment for exactly that reason, so the
    batch is how a download reads one. The whole set costs one engine call, and a data type's
    `versionId` is its environment id, which changes when the type is republished. `modifiedAt` is
    `null`: the type engine records a creation time, not a modification time, so there is nothing to
    report that would mean what the field says.

    **All four kinds of folder are listed, under two object types.** A knowledge centre, a knowledge
    folder and a rules folder are Content objects, are listed as `FOLDER`, and cost the bulk sweep
    nothing. A process-model folder is not a Content object at all — it lives in the process design
    engine — so it is listed as **`PROCESS_MODEL_FOLDER`** and read one at a time, and its `versionId`
    is its last-modified time in milliseconds because a process-model folder carries no version of any
    kind. Compare that token for equality against a stored baseline; do not parse it or order by it.

    The split is by owning service, which is what decides everything a client can do with the entry: a
    `PROCESS_MODEL_FOLDER` has no version history, its roles are the process family's rather than
    Content's, and its numeric id comes from a different sequence than a Content object's. Read
    `folderType` on the batched body to tell the three `FOLDER` kinds apart from each other. The
    process-model folder is the one that matters most — an application gets exactly one when it is
    created, and it is the only folder a process model can be placed in, so a client that enumerates
    from this manifest and never receives it has no answer to where a new process model goes.

    **The application itself is one of the entries**, as `APPLICATION`. It costs this endpoint nothing
    (the bean is already resolved to answer at all) and saves the caller a request: post it back to
    `/objects/batch` and the application's name and description arrive with the objects, where they
    would otherwise take a separate `GET /applications/{appUuid}`. Its `modifiedAt` costs nothing
    either: an `Application` *is* a Content object — `getApplicationByUuid` resolves the current version
    of one — so the stamp is the content row's update time, read off the bean already in hand. Note that
    `GET /applications/{appUuid}` reports neither timestamp; this entry is where an application's
    modification time comes from.

    **An `APPLICATION` entry's `versionId` is always `null`, and the stamp is the token to use.** The
    platform does hold a content version id for an application, and it is not reported here because it
    does not move: every application save rewrites the current version in place, and only importing an
    application creates a new one. So the id stays at `1` while the name, description, prefix and
    contents all change. Since a client compares this field for equality to decide an object is
    unchanged, a constant would be worse than an absent one. Compare `modifiedAt` instead — it moves on
    a rename.

    **An AI skill's change token is its `modifiedAt`, from the service that owns it, in one request.**
    An AI skill is a remote design object: this site stores its UUID and its type and nothing temporal,
    so the stamp comes from a single bulk query to the owning service covering every skill in the
    application at once — not one request per skill, and not a read of any skill's configuration. That
    query is made only when the application holds at least one skill. If it cannot be made, or the
    service does not answer for a skill, that skill is listed with `modifiedAt` `null` rather than
    dropped: the list has to be complete, and `null` means "changed".

    **An `AI_SKILL` entry's `versionId` is `null` too, for a sharper version of the same reason.** The
    owning service keeps a `versionUuid` per skill, and reporting it was tried and withdrawn: it rotates
    only when that service considers the skill changed, and it decides that from a property map carrying
    neither the name nor the description. A write to either through `PUT /ai-skills/{uuid}` therefore
    leaves the `versionUuid` alone — so a client comparing it would rule an edited skill out as
    unchanged. The stamp does move for that write. Neither field is a version history handle: do not
    expect `GET /objects/{uuid}/versions` or `?version=` to accept anything for a skill, because a skill
    has no numbered history anywhere.

    The batched `APPLICATION` body carries the application's metadata only: **no list of the objects it
    contains.** This manifest is the answer to what an application holds, and a client writing the
    batched body to a file must not make whoever edits that file responsible for maintaining the
    contents. `GET /applications/{appUuid}` is where `defaultObjects` lives, and resolving it is why
    that route costs seconds on a large application while the batched form is free.

    Args:
        app_uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ObjectManifest]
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
) -> Error | ObjectManifest | None:
    """List every object in an application with a change token

     Returns one `{uuid, objectType, name, versionId, modifiedAt}` entry for every object in the
    application that the caller can see, in a single request. This is the first half of the bulk-
    download pair; `POST /objects/batch` is the second.

    **Intended use.** Fetch the manifest once, then slice `items` into chunks of at most 500 UUIDs and
    post each chunk to `/objects/batch`. Because the client holds the whole list before it fetches the
    first body, it knows the exact progress denominator, can resume a partial download chunk by chunk,
    and can turn a full sync into an incremental one by diffing `versionId` against a stored baseline
    and fetching only the objects whose token changed.

    **Why this is not server-paged.** Paging a stream merged across Appian's independent backends is
    quadratic — page N costs O(N x pageSize) per engine, because each backend must be asked for `offset
    + limit` rows before the merge and slice. Offset paging over a live object set also skips and
    duplicates objects whenever anything is created or deleted mid-download, which is near-certain on an
    application that takes minutes to fetch. Returning the whole list avoids both. An entry is roughly
    100 bytes, so 10,000 objects is on the order of a megabyte.

    **Ordering** is by `(objectType, uuid)` — a stable total order, since `uuid` is the only field
    comparable across backends. A client that preserves manifest order produces chunks that fall largely
    within one backend, which is what lets `/objects/batch` use bulk engine calls.

    **Coverage.** Every `objectType` emitted is one `/objects/batch` can return a body for, so any entry
    can be posted back. Object kinds the plugin can enumerate but not return as a definition are
    therefore omitted: AI agents and robotic tasks are list-only in this plugin. AI skills are **not**
    in that list — they are listed here and `/objects/batch` renders one. Objects the caller cannot view
    are omitted rather than reported as errors — including groups, whose visibility this endpoint
    resolves per group so that it cannot list one the batch would refuse.

    **So are objects the application still lists and the site no longer holds.** Deleting an Appian
    object does not take its UUID out of its application's contents: the UUID is kept so that
    reimporting the object puts it back in the same application. That makes an application's contents a
    claim about what it *would* hold, so this endpoint asks the owning service about every UUID in it
    and omits the ones nothing answers for. Expect a manifest to be **shorter than `GET
    /applications/{appUuid}` reports** for an application that has had objects deleted, and expect that
    count to agree with the per-type list routes (`/applications/{appUuid}/ai-skills` and its siblings),
    which have always filtered the same way. Before this endpoint did, one application listed 59 record
    types and 59 AI skills where the site held 47 and 15, and a client that posted the manifest back got
    56 `not_found` items it could do nothing with.

    An object the caller may not read is not listed either, whatever its type: its uuid, type and
    version are what the caller was refused. A client should therefore read an object missing from the
    manifest as one to ask about, not as a deletion. One that exists and merely cannot be read for
    another reason — a transient backend failure, an accessor this platform lacks — is still listed,
    with the fields that read would have carried absent. There remains one case this cannot cover: an
    object deleted in the window between the manifest and the batch, which is reported as a failed item
    because a batch item carries no machine-readable "not found" code to tell it from a real error.

    **Every entry carries a `name`**, so a client can label what it is downloading before it has
    downloaded it — which matters most for the entries it will never get a body for, since a client that
    draws what an application contains has nothing else to put on one. It is the designer's name for the
    object, and it costs no extra request: every read this endpoint already makes for a change token or
    a timestamp yields the name as well. It is absent, never blank, when that read failed.

    **Every entry carries a `modifiedAt` except one kind.** It is `yyyy-MM-dd HH:mm:ss` in the server's
    local time, with `.SSS` when the backend's stamp has milliseconds, and no timezone offset in either
    form — one response can carry both precisions, so parse for both. The exception is `DATA_TYPE`,
    where the type engine records a creation time rather than a modification time. A record type and a
    site cost one extra read each for theirs, which is affordable because an application has tens of
    them rather than the thousands of content objects this endpoint reads in bulk; a portal's and a
    group's come off a bean it already fetches. A read that fails costs the timestamp and not the entry:
    `modifiedAt` comes back `null` and the object is still listed, because a client's download depends
    on the list being complete and only its display depends on the date. Use it for display and diff on
    `versionId` — two edits inside one stamp's resolution are one value.

    **Groups have no change token.** Their `versionId` is always `null`, and permanently: the
    personalization engine exposes no version id and no version UUID for a group, so there is nothing to
    report. Since `null` means "changed", an incremental sync re-fetches every group each time. That is
    cheap — a group rides in a batch like anything else, rather than costing one request each. Its
    `modifiedAt` is filled, though, and the two fields are independent: the engine does maintain a
    group's last-modified time — it is what the designer's own group list sorts by — and the bean this
    endpoint already reads to check visibility carries it.

    **A portal's change token is a UUID, not a number.** `versionId` on a `PORTAL` entry is the portal's
    rotating optimistic-concurrency token: it changes on every write, which is all an incremental sync
    needs, but it is not the coordinate `GET /objects/{uuid}/versions` and `?version=` use — those are
    positional integers. Compare it for equality against a stored baseline and nothing else. Listing a
    portal costs one read each, because the application bean names the UUIDs without saying which of
    them this caller may see, and an entry the batch would refuse is worse than an omission. That read
    is also where a portal's `modifiedAt` comes from, so the timestamp costs nothing once the entry is
    there. A portal's published state is not part of its entry or its body; read it from `GET
    /portals/{uuid}`'s `publish`, and change it through the publish endpoints.

    **A tempo report's change token is a UUID too, and it is the only one it has.** A `TEMPO_REPORT`
    entry's `versionId` is the report's `versionUuid`, which rotates on every write — so compare it for
    equality and nothing else. Unlike a portal there is no positional alternative anywhere: the platform
    stores no numbered history for a report, so `GET /objects/{uuid}/versions` refuses one and
    `?version=` has nothing to name. Listing a report costs one read each, for the same reason a portal
    does.

    **A task report is not listed.** A tempo report and a task report are one stored object told apart
    by a flag, but they are separate objects to an application and this API serves only the tempo half —
    so a task report is omitted rather than listed under an `objectType` whose body shape it would not
    match. A client syncing an application therefore never sees one, and a site page targeting one has
    no entry to resolve against.

    **Process HQ dashboards and reports are listed here and served by `/objects/batch`, and by nothing
    else.** There is no `GET /phq-dashboards/{uuid}` and no write route of any kind, so these two
    endpoints are the whole of their API surface — see `PhqDashboard` and `PhqReport` for the body.
    Their `versionId` is a UUID that rotates on every update, like a portal's and a tempo report's, and
    they have no numbered history either. Both cost one read each, for the reason a portal does: the
    application bean names the UUIDs without saying which of them this caller may see, and an entry the
    batch would refuse is worse than an omission.

    **A Data Fabric Insights site page has nothing to list.** It targets no object — the page carries
    its configuration inline, which is why its entry in a site's `pages` has an empty `targetUuid` — so
    its absence from the manifest is not a gap.

    **A data type's `uuid` is a qualified name, not a UUID.** A `DATA_TYPE` entry is addressed by
    `{namespace}LocalName` — the product's own identity for a custom data type — and is posted back to
    `/objects/batch` in that form like any other entry. A client that keys objects by the field is
    unaffected; one that validates the shape of a UUID, or builds a path segment out of one, is not.
    There is no single-object route taking a data type as a path segment for exactly that reason, so the
    batch is how a download reads one. The whole set costs one engine call, and a data type's
    `versionId` is its environment id, which changes when the type is republished. `modifiedAt` is
    `null`: the type engine records a creation time, not a modification time, so there is nothing to
    report that would mean what the field says.

    **All four kinds of folder are listed, under two object types.** A knowledge centre, a knowledge
    folder and a rules folder are Content objects, are listed as `FOLDER`, and cost the bulk sweep
    nothing. A process-model folder is not a Content object at all — it lives in the process design
    engine — so it is listed as **`PROCESS_MODEL_FOLDER`** and read one at a time, and its `versionId`
    is its last-modified time in milliseconds because a process-model folder carries no version of any
    kind. Compare that token for equality against a stored baseline; do not parse it or order by it.

    The split is by owning service, which is what decides everything a client can do with the entry: a
    `PROCESS_MODEL_FOLDER` has no version history, its roles are the process family's rather than
    Content's, and its numeric id comes from a different sequence than a Content object's. Read
    `folderType` on the batched body to tell the three `FOLDER` kinds apart from each other. The
    process-model folder is the one that matters most — an application gets exactly one when it is
    created, and it is the only folder a process model can be placed in, so a client that enumerates
    from this manifest and never receives it has no answer to where a new process model goes.

    **The application itself is one of the entries**, as `APPLICATION`. It costs this endpoint nothing
    (the bean is already resolved to answer at all) and saves the caller a request: post it back to
    `/objects/batch` and the application's name and description arrive with the objects, where they
    would otherwise take a separate `GET /applications/{appUuid}`. Its `modifiedAt` costs nothing
    either: an `Application` *is* a Content object — `getApplicationByUuid` resolves the current version
    of one — so the stamp is the content row's update time, read off the bean already in hand. Note that
    `GET /applications/{appUuid}` reports neither timestamp; this entry is where an application's
    modification time comes from.

    **An `APPLICATION` entry's `versionId` is always `null`, and the stamp is the token to use.** The
    platform does hold a content version id for an application, and it is not reported here because it
    does not move: every application save rewrites the current version in place, and only importing an
    application creates a new one. So the id stays at `1` while the name, description, prefix and
    contents all change. Since a client compares this field for equality to decide an object is
    unchanged, a constant would be worse than an absent one. Compare `modifiedAt` instead — it moves on
    a rename.

    **An AI skill's change token is its `modifiedAt`, from the service that owns it, in one request.**
    An AI skill is a remote design object: this site stores its UUID and its type and nothing temporal,
    so the stamp comes from a single bulk query to the owning service covering every skill in the
    application at once — not one request per skill, and not a read of any skill's configuration. That
    query is made only when the application holds at least one skill. If it cannot be made, or the
    service does not answer for a skill, that skill is listed with `modifiedAt` `null` rather than
    dropped: the list has to be complete, and `null` means "changed".

    **An `AI_SKILL` entry's `versionId` is `null` too, for a sharper version of the same reason.** The
    owning service keeps a `versionUuid` per skill, and reporting it was tried and withdrawn: it rotates
    only when that service considers the skill changed, and it decides that from a property map carrying
    neither the name nor the description. A write to either through `PUT /ai-skills/{uuid}` therefore
    leaves the `versionUuid` alone — so a client comparing it would rule an edited skill out as
    unchanged. The stamp does move for that write. Neither field is a version history handle: do not
    expect `GET /objects/{uuid}/versions` or `?version=` to accept anything for a skill, because a skill
    has no numbered history anywhere.

    The batched `APPLICATION` body carries the application's metadata only: **no list of the objects it
    contains.** This manifest is the answer to what an application holds, and a client writing the
    batched body to a file must not make whoever edits that file responsible for maintaining the
    contents. `GET /applications/{appUuid}` is where `defaultObjects` lives, and resolving it is why
    that route costs seconds on a large application while the batched form is free.

    Args:
        app_uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ObjectManifest
    """

    return (
        await asyncio_detailed(
            app_uuid=app_uuid,
            client=client,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
