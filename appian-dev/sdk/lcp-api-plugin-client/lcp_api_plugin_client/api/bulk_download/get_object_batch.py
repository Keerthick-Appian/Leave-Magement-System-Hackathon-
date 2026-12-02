from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.object_batch_request import ObjectBatchRequest
from ...models.object_batch_response import ObjectBatchResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: ObjectBatchRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_appian_api_version, Unset):
        headers["X-Appian-Api-Version"] = x_appian_api_version

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/objects/batch",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | ObjectBatchResponse | None:
    if response.status_code == 200:
        response_200 = ObjectBatchResponse.from_dict(response.json())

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
) -> Response[Error | ObjectBatchResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ObjectBatchRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | ObjectBatchResponse]:
    """Get many design object definitions in one request

     Returns the full definition of each requested object, up to 500 per request. This is the second half
    of the bulk-download pair; `GET /applications/{appUuid}/manifest` is the first.

    **Why batch at all.** The cost of downloading an application is dominated by request count, not by
    retrieval. Every request to the plugin passes through basic authentication whose password hash costs
    around 700ms of server CPU, on development servers that typically have two cores running everything.
    Issuing those requests concurrently does not help — the CPU is the constraint, and several backend
    engines (the content engine among them) are single-threaded. So the lever is doing more per request:
    one authentication for hundreds of objects instead of one apiece. Inside a request the win comes
    from grouping UUIDs by *backing service*: content-backed objects (expression rules, interfaces,
    constants, documents, folders, integrations) are the bulk of any application and resolve in two bulk
    engine calls per chunk however many distinct types the chunk spans. Posting manifest-ordered chunks
    therefore costs less than posting a random mix.

    **Partial success is normal.** The response is always `200` when the request itself is well-formed;
    each item carries its own `status`. One object the caller cannot see, or that fails to render, does
    not sink the other 499 — a client that had to re-request the whole chunk on any failure would lose
    most of the benefit of batching. Check `errors` for the count and the per-item `message` for the
    reason.

    **Results are keyed by UUID, never by position.** A batch mixes services whose bulk calls return
    short or reordered results, so do not zip the response against the request by index. Items are
    emitted in request order and duplicate UUIDs are collapsed, so `total` may be smaller than the
    number of UUIDs sent.

    **Bodies are byte-identical to the single-object endpoints.** Each `object` is rendered through the
    same code path as the corresponding `GET`, so a batched definition and an individually fetched one
    cannot drift. Designer URLs are the one exception: they are omitted here because they depend on the
    request URL and cost a lookup per object.

    **Groups are served here too**, matching `GET /groups/{uuid}` minus the designer URL. They cost the
    endpoint nothing extra: resolving the UUID already yields the group itself, and its JSON is a pure
    mapping of it. That matters because a group is otherwise one authenticated request each — on one
    real application, 9 groups were 13 of the 25 seconds a download took. A group's `members` are not
    part of its definition; read them from `GET /groups/{uuid}/members`.

    **So is the application**, which the manifest lists as an entry of its own. The body is its metadata
    — `uuid`, `name`, `description`, `prefix`, `urlIdentifier` — and **not** the list of objects it
    contains: the manifest answers that, and a client writing this body to an editable file must not
    make its editor the maintainer of the application's contents. `defaultObjects` is therefore absent
    here and present on `GET /applications/{appUuid}`, whose resolution of it is why that route costs
    seconds on a large application. Everything the two both return is identical. `name` and
    `description` are writable through `PUT /applications/{appUuid}`; the rest is not.

    **Portals are served here too**, matching `GET /portals/{uuid}` — the same mapper call with the same
    `versionId`, so the two bodies cannot drift. Like a group and an application, a portal costs this
    endpoint nothing extra: resolving the UUID already yields the portal bean, and its version token is
    a field on it. Its `pages` ride the body, so a batched portal is a complete definition — which
    matters, because `PUT /portals/{uuid}` refuses a portal with no pages. `publish` is present and
    describes state this endpoint did not fetch fresh: publishing writes a separate table without
    touching the portal row, so a cached bean can carry a stale `publish` straight after a publish or
    unpublish. Read it from `GET /portals/{uuid}` when it matters.

    **Tempo reports are served here too**, matching `GET /tempo-reports/{uuid}` minus the designer URL —
    the same mapper call with the same token, so the two bodies cannot drift. Like a portal it costs
    this endpoint nothing extra: resolving the UUID already yields the report bean and its `versionUuid`
    is a field on it. This is the route a download of a site depends on, because a page whose target is
    a report has nothing to resolve without it. A **task** report is not served: it is the same stored
    object with a flag set, this API serves only the tempo half, and its UUID is an ordinary not-found
    error item rather than a report-shaped body.

    **A process-model folder is served here too**, under its own `objectType` of `PROCESS_MODEL_FOLDER`,
    in the same body shape `GET /folders/{uuid}` returns minus the designer URL and with `folderType:
    PROCESS_MODEL_FOLDER`. It has an object type of its own because it is the one kind of folder that is
    not a Content object: it lives in the process design engine, so the bulk content path cannot claim
    it and it is resolved through a service of its own. Its `path`, `createdAt`, `modifiedAt` and
    `parentFolderUuid` are always `null` — a process-model folder is in no content hierarchy and has
    none of them — which is the same body the single-folder route returns for one.

    **Data types are served here too**, matching `GET /data-types?qualifiedName=`, and for a data type
    this is not merely the cheap route but the *only* bulk one: a data type is identified by a qualified
    name rather than a UUID, a qualified name can contain a slash, and a percent-encoded slash in a path
    is rejected by the servlet container with a `400` before the plugin sees it. So a `uuid` in this
    request may be `{namespace}LocalName`, exactly as the manifest emitted it. Like a group, an
    application and a portal it costs the endpoint nothing extra beyond a type-service handle —
    resolving the name already yields the type bean, and its fields hang off it. A qualified name no
    type answers to is an ordinary not-found error item, not a data-type-shaped body.

    **Sections carry what a definition does not.** Several sub-resources live outside an object's
    definition and are served by their own routes — an expression rule's or interface's test cases, a
    record type's fields, views, actions and user filters, and any object's security role map. Fetching
    them per object would undo the batching: one extra authenticated request each, and for a record type
    four. Name them in `includeSections` and they arrive as *siblings* of `object` — `views`, not
    `object.views` — so the definition stays byte-identical to the single-object `GET`.

    Sections are opt-in, and none of them costs a request. `test-cases` costs one extra bulk engine call
    per chunk; the four record-type sections cost **nothing at all**, because each is a projection of
    the very definition this endpoint already fetched to render the parent. That is the whole reason
    they are here: on one real application the four per-record-type routes were 100 requests and 90% of
    a download's wall clock, against 3% for the batch that carried all 345 definitions.

    `security` is the one section that is not free: a role map is not in any definition, so it costs one
    engine call per object. It is still far cheaper than the alternative — a per-object `GET
    /objects/{uuid}/security` is an authenticated request each — and it is what makes it possible for a
    download to hold security at all, and therefore for an agent to edit security the way it edits
    everything else. To keep the cost to one call it does **not** resolve what an object inherits from
    its parent folders: the inherited lists arrive null rather than empty, which says "not read" rather
    than "nothing inherited". Ask the per-object route when you need them.

    A section is present only on the items whose type has it, and absent from every other item in the
    same chunk. `security` is on every type but one: a data type has no role map of its own, so it
    carries neither `security` nor `security-error`. `relationships` is deliberately not a section: a
    record type's definition already carries it complete, so asking for it would be a `400`. An
    unrecognized section name is a `400` rather than a silently absent section, because a client reading
    absence as "this record type has no views" would write that to disk as fact.

    Args:
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (ObjectBatchRequest): A chunk of UUIDs to fetch definitions for.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ObjectBatchResponse]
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
    body: ObjectBatchRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | ObjectBatchResponse | None:
    """Get many design object definitions in one request

     Returns the full definition of each requested object, up to 500 per request. This is the second half
    of the bulk-download pair; `GET /applications/{appUuid}/manifest` is the first.

    **Why batch at all.** The cost of downloading an application is dominated by request count, not by
    retrieval. Every request to the plugin passes through basic authentication whose password hash costs
    around 700ms of server CPU, on development servers that typically have two cores running everything.
    Issuing those requests concurrently does not help — the CPU is the constraint, and several backend
    engines (the content engine among them) are single-threaded. So the lever is doing more per request:
    one authentication for hundreds of objects instead of one apiece. Inside a request the win comes
    from grouping UUIDs by *backing service*: content-backed objects (expression rules, interfaces,
    constants, documents, folders, integrations) are the bulk of any application and resolve in two bulk
    engine calls per chunk however many distinct types the chunk spans. Posting manifest-ordered chunks
    therefore costs less than posting a random mix.

    **Partial success is normal.** The response is always `200` when the request itself is well-formed;
    each item carries its own `status`. One object the caller cannot see, or that fails to render, does
    not sink the other 499 — a client that had to re-request the whole chunk on any failure would lose
    most of the benefit of batching. Check `errors` for the count and the per-item `message` for the
    reason.

    **Results are keyed by UUID, never by position.** A batch mixes services whose bulk calls return
    short or reordered results, so do not zip the response against the request by index. Items are
    emitted in request order and duplicate UUIDs are collapsed, so `total` may be smaller than the
    number of UUIDs sent.

    **Bodies are byte-identical to the single-object endpoints.** Each `object` is rendered through the
    same code path as the corresponding `GET`, so a batched definition and an individually fetched one
    cannot drift. Designer URLs are the one exception: they are omitted here because they depend on the
    request URL and cost a lookup per object.

    **Groups are served here too**, matching `GET /groups/{uuid}` minus the designer URL. They cost the
    endpoint nothing extra: resolving the UUID already yields the group itself, and its JSON is a pure
    mapping of it. That matters because a group is otherwise one authenticated request each — on one
    real application, 9 groups were 13 of the 25 seconds a download took. A group's `members` are not
    part of its definition; read them from `GET /groups/{uuid}/members`.

    **So is the application**, which the manifest lists as an entry of its own. The body is its metadata
    — `uuid`, `name`, `description`, `prefix`, `urlIdentifier` — and **not** the list of objects it
    contains: the manifest answers that, and a client writing this body to an editable file must not
    make its editor the maintainer of the application's contents. `defaultObjects` is therefore absent
    here and present on `GET /applications/{appUuid}`, whose resolution of it is why that route costs
    seconds on a large application. Everything the two both return is identical. `name` and
    `description` are writable through `PUT /applications/{appUuid}`; the rest is not.

    **Portals are served here too**, matching `GET /portals/{uuid}` — the same mapper call with the same
    `versionId`, so the two bodies cannot drift. Like a group and an application, a portal costs this
    endpoint nothing extra: resolving the UUID already yields the portal bean, and its version token is
    a field on it. Its `pages` ride the body, so a batched portal is a complete definition — which
    matters, because `PUT /portals/{uuid}` refuses a portal with no pages. `publish` is present and
    describes state this endpoint did not fetch fresh: publishing writes a separate table without
    touching the portal row, so a cached bean can carry a stale `publish` straight after a publish or
    unpublish. Read it from `GET /portals/{uuid}` when it matters.

    **Tempo reports are served here too**, matching `GET /tempo-reports/{uuid}` minus the designer URL —
    the same mapper call with the same token, so the two bodies cannot drift. Like a portal it costs
    this endpoint nothing extra: resolving the UUID already yields the report bean and its `versionUuid`
    is a field on it. This is the route a download of a site depends on, because a page whose target is
    a report has nothing to resolve without it. A **task** report is not served: it is the same stored
    object with a flag set, this API serves only the tempo half, and its UUID is an ordinary not-found
    error item rather than a report-shaped body.

    **A process-model folder is served here too**, under its own `objectType` of `PROCESS_MODEL_FOLDER`,
    in the same body shape `GET /folders/{uuid}` returns minus the designer URL and with `folderType:
    PROCESS_MODEL_FOLDER`. It has an object type of its own because it is the one kind of folder that is
    not a Content object: it lives in the process design engine, so the bulk content path cannot claim
    it and it is resolved through a service of its own. Its `path`, `createdAt`, `modifiedAt` and
    `parentFolderUuid` are always `null` — a process-model folder is in no content hierarchy and has
    none of them — which is the same body the single-folder route returns for one.

    **Data types are served here too**, matching `GET /data-types?qualifiedName=`, and for a data type
    this is not merely the cheap route but the *only* bulk one: a data type is identified by a qualified
    name rather than a UUID, a qualified name can contain a slash, and a percent-encoded slash in a path
    is rejected by the servlet container with a `400` before the plugin sees it. So a `uuid` in this
    request may be `{namespace}LocalName`, exactly as the manifest emitted it. Like a group, an
    application and a portal it costs the endpoint nothing extra beyond a type-service handle —
    resolving the name already yields the type bean, and its fields hang off it. A qualified name no
    type answers to is an ordinary not-found error item, not a data-type-shaped body.

    **Sections carry what a definition does not.** Several sub-resources live outside an object's
    definition and are served by their own routes — an expression rule's or interface's test cases, a
    record type's fields, views, actions and user filters, and any object's security role map. Fetching
    them per object would undo the batching: one extra authenticated request each, and for a record type
    four. Name them in `includeSections` and they arrive as *siblings* of `object` — `views`, not
    `object.views` — so the definition stays byte-identical to the single-object `GET`.

    Sections are opt-in, and none of them costs a request. `test-cases` costs one extra bulk engine call
    per chunk; the four record-type sections cost **nothing at all**, because each is a projection of
    the very definition this endpoint already fetched to render the parent. That is the whole reason
    they are here: on one real application the four per-record-type routes were 100 requests and 90% of
    a download's wall clock, against 3% for the batch that carried all 345 definitions.

    `security` is the one section that is not free: a role map is not in any definition, so it costs one
    engine call per object. It is still far cheaper than the alternative — a per-object `GET
    /objects/{uuid}/security` is an authenticated request each — and it is what makes it possible for a
    download to hold security at all, and therefore for an agent to edit security the way it edits
    everything else. To keep the cost to one call it does **not** resolve what an object inherits from
    its parent folders: the inherited lists arrive null rather than empty, which says "not read" rather
    than "nothing inherited". Ask the per-object route when you need them.

    A section is present only on the items whose type has it, and absent from every other item in the
    same chunk. `security` is on every type but one: a data type has no role map of its own, so it
    carries neither `security` nor `security-error`. `relationships` is deliberately not a section: a
    record type's definition already carries it complete, so asking for it would be a `400`. An
    unrecognized section name is a `400` rather than a silently absent section, because a client reading
    absence as "this record type has no views" would write that to disk as fact.

    Args:
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (ObjectBatchRequest): A chunk of UUIDs to fetch definitions for.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ObjectBatchResponse
    """

    return sync_detailed(
        client=client,
        body=body,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ObjectBatchRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | ObjectBatchResponse]:
    """Get many design object definitions in one request

     Returns the full definition of each requested object, up to 500 per request. This is the second half
    of the bulk-download pair; `GET /applications/{appUuid}/manifest` is the first.

    **Why batch at all.** The cost of downloading an application is dominated by request count, not by
    retrieval. Every request to the plugin passes through basic authentication whose password hash costs
    around 700ms of server CPU, on development servers that typically have two cores running everything.
    Issuing those requests concurrently does not help — the CPU is the constraint, and several backend
    engines (the content engine among them) are single-threaded. So the lever is doing more per request:
    one authentication for hundreds of objects instead of one apiece. Inside a request the win comes
    from grouping UUIDs by *backing service*: content-backed objects (expression rules, interfaces,
    constants, documents, folders, integrations) are the bulk of any application and resolve in two bulk
    engine calls per chunk however many distinct types the chunk spans. Posting manifest-ordered chunks
    therefore costs less than posting a random mix.

    **Partial success is normal.** The response is always `200` when the request itself is well-formed;
    each item carries its own `status`. One object the caller cannot see, or that fails to render, does
    not sink the other 499 — a client that had to re-request the whole chunk on any failure would lose
    most of the benefit of batching. Check `errors` for the count and the per-item `message` for the
    reason.

    **Results are keyed by UUID, never by position.** A batch mixes services whose bulk calls return
    short or reordered results, so do not zip the response against the request by index. Items are
    emitted in request order and duplicate UUIDs are collapsed, so `total` may be smaller than the
    number of UUIDs sent.

    **Bodies are byte-identical to the single-object endpoints.** Each `object` is rendered through the
    same code path as the corresponding `GET`, so a batched definition and an individually fetched one
    cannot drift. Designer URLs are the one exception: they are omitted here because they depend on the
    request URL and cost a lookup per object.

    **Groups are served here too**, matching `GET /groups/{uuid}` minus the designer URL. They cost the
    endpoint nothing extra: resolving the UUID already yields the group itself, and its JSON is a pure
    mapping of it. That matters because a group is otherwise one authenticated request each — on one
    real application, 9 groups were 13 of the 25 seconds a download took. A group's `members` are not
    part of its definition; read them from `GET /groups/{uuid}/members`.

    **So is the application**, which the manifest lists as an entry of its own. The body is its metadata
    — `uuid`, `name`, `description`, `prefix`, `urlIdentifier` — and **not** the list of objects it
    contains: the manifest answers that, and a client writing this body to an editable file must not
    make its editor the maintainer of the application's contents. `defaultObjects` is therefore absent
    here and present on `GET /applications/{appUuid}`, whose resolution of it is why that route costs
    seconds on a large application. Everything the two both return is identical. `name` and
    `description` are writable through `PUT /applications/{appUuid}`; the rest is not.

    **Portals are served here too**, matching `GET /portals/{uuid}` — the same mapper call with the same
    `versionId`, so the two bodies cannot drift. Like a group and an application, a portal costs this
    endpoint nothing extra: resolving the UUID already yields the portal bean, and its version token is
    a field on it. Its `pages` ride the body, so a batched portal is a complete definition — which
    matters, because `PUT /portals/{uuid}` refuses a portal with no pages. `publish` is present and
    describes state this endpoint did not fetch fresh: publishing writes a separate table without
    touching the portal row, so a cached bean can carry a stale `publish` straight after a publish or
    unpublish. Read it from `GET /portals/{uuid}` when it matters.

    **Tempo reports are served here too**, matching `GET /tempo-reports/{uuid}` minus the designer URL —
    the same mapper call with the same token, so the two bodies cannot drift. Like a portal it costs
    this endpoint nothing extra: resolving the UUID already yields the report bean and its `versionUuid`
    is a field on it. This is the route a download of a site depends on, because a page whose target is
    a report has nothing to resolve without it. A **task** report is not served: it is the same stored
    object with a flag set, this API serves only the tempo half, and its UUID is an ordinary not-found
    error item rather than a report-shaped body.

    **A process-model folder is served here too**, under its own `objectType` of `PROCESS_MODEL_FOLDER`,
    in the same body shape `GET /folders/{uuid}` returns minus the designer URL and with `folderType:
    PROCESS_MODEL_FOLDER`. It has an object type of its own because it is the one kind of folder that is
    not a Content object: it lives in the process design engine, so the bulk content path cannot claim
    it and it is resolved through a service of its own. Its `path`, `createdAt`, `modifiedAt` and
    `parentFolderUuid` are always `null` — a process-model folder is in no content hierarchy and has
    none of them — which is the same body the single-folder route returns for one.

    **Data types are served here too**, matching `GET /data-types?qualifiedName=`, and for a data type
    this is not merely the cheap route but the *only* bulk one: a data type is identified by a qualified
    name rather than a UUID, a qualified name can contain a slash, and a percent-encoded slash in a path
    is rejected by the servlet container with a `400` before the plugin sees it. So a `uuid` in this
    request may be `{namespace}LocalName`, exactly as the manifest emitted it. Like a group, an
    application and a portal it costs the endpoint nothing extra beyond a type-service handle —
    resolving the name already yields the type bean, and its fields hang off it. A qualified name no
    type answers to is an ordinary not-found error item, not a data-type-shaped body.

    **Sections carry what a definition does not.** Several sub-resources live outside an object's
    definition and are served by their own routes — an expression rule's or interface's test cases, a
    record type's fields, views, actions and user filters, and any object's security role map. Fetching
    them per object would undo the batching: one extra authenticated request each, and for a record type
    four. Name them in `includeSections` and they arrive as *siblings* of `object` — `views`, not
    `object.views` — so the definition stays byte-identical to the single-object `GET`.

    Sections are opt-in, and none of them costs a request. `test-cases` costs one extra bulk engine call
    per chunk; the four record-type sections cost **nothing at all**, because each is a projection of
    the very definition this endpoint already fetched to render the parent. That is the whole reason
    they are here: on one real application the four per-record-type routes were 100 requests and 90% of
    a download's wall clock, against 3% for the batch that carried all 345 definitions.

    `security` is the one section that is not free: a role map is not in any definition, so it costs one
    engine call per object. It is still far cheaper than the alternative — a per-object `GET
    /objects/{uuid}/security` is an authenticated request each — and it is what makes it possible for a
    download to hold security at all, and therefore for an agent to edit security the way it edits
    everything else. To keep the cost to one call it does **not** resolve what an object inherits from
    its parent folders: the inherited lists arrive null rather than empty, which says "not read" rather
    than "nothing inherited". Ask the per-object route when you need them.

    A section is present only on the items whose type has it, and absent from every other item in the
    same chunk. `security` is on every type but one: a data type has no role map of its own, so it
    carries neither `security` nor `security-error`. `relationships` is deliberately not a section: a
    record type's definition already carries it complete, so asking for it would be a `400`. An
    unrecognized section name is a `400` rather than a silently absent section, because a client reading
    absence as "this record type has no views" would write that to disk as fact.

    Args:
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (ObjectBatchRequest): A chunk of UUIDs to fetch definitions for.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ObjectBatchResponse]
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
    body: ObjectBatchRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | ObjectBatchResponse | None:
    """Get many design object definitions in one request

     Returns the full definition of each requested object, up to 500 per request. This is the second half
    of the bulk-download pair; `GET /applications/{appUuid}/manifest` is the first.

    **Why batch at all.** The cost of downloading an application is dominated by request count, not by
    retrieval. Every request to the plugin passes through basic authentication whose password hash costs
    around 700ms of server CPU, on development servers that typically have two cores running everything.
    Issuing those requests concurrently does not help — the CPU is the constraint, and several backend
    engines (the content engine among them) are single-threaded. So the lever is doing more per request:
    one authentication for hundreds of objects instead of one apiece. Inside a request the win comes
    from grouping UUIDs by *backing service*: content-backed objects (expression rules, interfaces,
    constants, documents, folders, integrations) are the bulk of any application and resolve in two bulk
    engine calls per chunk however many distinct types the chunk spans. Posting manifest-ordered chunks
    therefore costs less than posting a random mix.

    **Partial success is normal.** The response is always `200` when the request itself is well-formed;
    each item carries its own `status`. One object the caller cannot see, or that fails to render, does
    not sink the other 499 — a client that had to re-request the whole chunk on any failure would lose
    most of the benefit of batching. Check `errors` for the count and the per-item `message` for the
    reason.

    **Results are keyed by UUID, never by position.** A batch mixes services whose bulk calls return
    short or reordered results, so do not zip the response against the request by index. Items are
    emitted in request order and duplicate UUIDs are collapsed, so `total` may be smaller than the
    number of UUIDs sent.

    **Bodies are byte-identical to the single-object endpoints.** Each `object` is rendered through the
    same code path as the corresponding `GET`, so a batched definition and an individually fetched one
    cannot drift. Designer URLs are the one exception: they are omitted here because they depend on the
    request URL and cost a lookup per object.

    **Groups are served here too**, matching `GET /groups/{uuid}` minus the designer URL. They cost the
    endpoint nothing extra: resolving the UUID already yields the group itself, and its JSON is a pure
    mapping of it. That matters because a group is otherwise one authenticated request each — on one
    real application, 9 groups were 13 of the 25 seconds a download took. A group's `members` are not
    part of its definition; read them from `GET /groups/{uuid}/members`.

    **So is the application**, which the manifest lists as an entry of its own. The body is its metadata
    — `uuid`, `name`, `description`, `prefix`, `urlIdentifier` — and **not** the list of objects it
    contains: the manifest answers that, and a client writing this body to an editable file must not
    make its editor the maintainer of the application's contents. `defaultObjects` is therefore absent
    here and present on `GET /applications/{appUuid}`, whose resolution of it is why that route costs
    seconds on a large application. Everything the two both return is identical. `name` and
    `description` are writable through `PUT /applications/{appUuid}`; the rest is not.

    **Portals are served here too**, matching `GET /portals/{uuid}` — the same mapper call with the same
    `versionId`, so the two bodies cannot drift. Like a group and an application, a portal costs this
    endpoint nothing extra: resolving the UUID already yields the portal bean, and its version token is
    a field on it. Its `pages` ride the body, so a batched portal is a complete definition — which
    matters, because `PUT /portals/{uuid}` refuses a portal with no pages. `publish` is present and
    describes state this endpoint did not fetch fresh: publishing writes a separate table without
    touching the portal row, so a cached bean can carry a stale `publish` straight after a publish or
    unpublish. Read it from `GET /portals/{uuid}` when it matters.

    **Tempo reports are served here too**, matching `GET /tempo-reports/{uuid}` minus the designer URL —
    the same mapper call with the same token, so the two bodies cannot drift. Like a portal it costs
    this endpoint nothing extra: resolving the UUID already yields the report bean and its `versionUuid`
    is a field on it. This is the route a download of a site depends on, because a page whose target is
    a report has nothing to resolve without it. A **task** report is not served: it is the same stored
    object with a flag set, this API serves only the tempo half, and its UUID is an ordinary not-found
    error item rather than a report-shaped body.

    **A process-model folder is served here too**, under its own `objectType` of `PROCESS_MODEL_FOLDER`,
    in the same body shape `GET /folders/{uuid}` returns minus the designer URL and with `folderType:
    PROCESS_MODEL_FOLDER`. It has an object type of its own because it is the one kind of folder that is
    not a Content object: it lives in the process design engine, so the bulk content path cannot claim
    it and it is resolved through a service of its own. Its `path`, `createdAt`, `modifiedAt` and
    `parentFolderUuid` are always `null` — a process-model folder is in no content hierarchy and has
    none of them — which is the same body the single-folder route returns for one.

    **Data types are served here too**, matching `GET /data-types?qualifiedName=`, and for a data type
    this is not merely the cheap route but the *only* bulk one: a data type is identified by a qualified
    name rather than a UUID, a qualified name can contain a slash, and a percent-encoded slash in a path
    is rejected by the servlet container with a `400` before the plugin sees it. So a `uuid` in this
    request may be `{namespace}LocalName`, exactly as the manifest emitted it. Like a group, an
    application and a portal it costs the endpoint nothing extra beyond a type-service handle —
    resolving the name already yields the type bean, and its fields hang off it. A qualified name no
    type answers to is an ordinary not-found error item, not a data-type-shaped body.

    **Sections carry what a definition does not.** Several sub-resources live outside an object's
    definition and are served by their own routes — an expression rule's or interface's test cases, a
    record type's fields, views, actions and user filters, and any object's security role map. Fetching
    them per object would undo the batching: one extra authenticated request each, and for a record type
    four. Name them in `includeSections` and they arrive as *siblings* of `object` — `views`, not
    `object.views` — so the definition stays byte-identical to the single-object `GET`.

    Sections are opt-in, and none of them costs a request. `test-cases` costs one extra bulk engine call
    per chunk; the four record-type sections cost **nothing at all**, because each is a projection of
    the very definition this endpoint already fetched to render the parent. That is the whole reason
    they are here: on one real application the four per-record-type routes were 100 requests and 90% of
    a download's wall clock, against 3% for the batch that carried all 345 definitions.

    `security` is the one section that is not free: a role map is not in any definition, so it costs one
    engine call per object. It is still far cheaper than the alternative — a per-object `GET
    /objects/{uuid}/security` is an authenticated request each — and it is what makes it possible for a
    download to hold security at all, and therefore for an agent to edit security the way it edits
    everything else. To keep the cost to one call it does **not** resolve what an object inherits from
    its parent folders: the inherited lists arrive null rather than empty, which says "not read" rather
    than "nothing inherited". Ask the per-object route when you need them.

    A section is present only on the items whose type has it, and absent from every other item in the
    same chunk. `security` is on every type but one: a data type has no role map of its own, so it
    carries neither `security` nor `security-error`. `relationships` is deliberately not a section: a
    record type's definition already carries it complete, so asking for it would be a `400`. An
    unrecognized section name is a `400` rather than a silently absent section, because a client reading
    absence as "this record type has no views" would write that to disk as fact.

    Args:
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (ObjectBatchRequest): A chunk of UUIDs to fetch definitions for.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ObjectBatchResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
