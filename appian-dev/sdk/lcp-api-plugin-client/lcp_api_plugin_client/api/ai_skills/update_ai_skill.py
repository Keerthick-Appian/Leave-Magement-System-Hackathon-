from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.ai_skill import AISkill
from ...models.error import Error
from ...models.update_ai_skill_request import UpdateAISkillRequest
from ...types import UNSET, Response, Unset


def _get_kwargs(
    uuid: str,
    *,
    body: UpdateAISkillRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_appian_api_version, Unset):
        headers["X-Appian-Api-Version"] = x_appian_api_version

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/ai-skills/{uuid}".format(
            uuid=quote(str(uuid), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> AISkill | Error | None:
    if response.status_code == 200:
        response_200 = AISkill.from_dict(response.json())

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[AISkill | Error]:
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
    body: UpdateAISkillRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[AISkill | Error]:
    """Update an AI skill

     Updates an AI skill's name, description or generative model configuration.

    **Implementation**: Backed by `AiSkillHandler.updateAiSkill()`.

    **This is a patch of an exported definition, not a write to this site.** The skill's whole
    definition is exported from the AI Skills service, the fields the body names are applied to it, and
    the definition is imported back — so a key the body does not name is byte-identical afterwards,
    which is how the configuration this API does not model survives a write to the part it does.
    `UpdateAiSkillRequest` states which fields are writable and why each refusal exists; there is no
    create and no delete, because the service mints a skill and its model ids and neither operation
    exists to route to.

    **Nothing is written unless everything is accepted.** Every reason is reported together in
    `details`, because a caller fixing one field per attempt pays a round trip into the remote service
    each time. A 400 therefore means the skill is untouched.

    **The 200 body is the skill re-exported, not this request echoed.** It has to be: the service's
    import status is no report of whether anything was stored — a name or description write always comes
    back `NOT_CHANGED` having persisted — and the service normalises what it accepts, storing a model
    name this site's catalogue does not offer as `UnsupportedModel` rather than refusing it. Only the
    read shows that.

    **There is no concurrency token**, so a write overwrites unconditionally: `versionId` reads null for
    an AI skill because the remote object's row holds no change stamp, and sending one is refused rather
    than ignored. The owning service does keep a `versionUuid`, and it is no substitute: it rotates only
    for changes that service recognises, and — per the `NOT_CHANGED` above — a name or description write
    is not one of them. That is why the application manifest reports a skill's `modifiedAt` and leaves
    its `versionId` null.

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (UpdateAISkillRequest): Request body for updating an AI skill's name, description or
            generative model configuration.

            **A patch, not a replacement.** The skill's whole definition is exported from the AI
            Skills service, the fields named here are applied to it, and the definition goes back.
            Every key this body does not name survives untouched — which is the only way the
            configuration this API does not model (`learned_mappings`, `featuresEnabled`, `metadata`'s
            reserved version keys, a stored JSON null) outlives a write to the part it does. So an
            omitted field means "leave what is stored", and there is no way to spell "clear it" except
            with a value: **an explicit `null` is refused wherever it appears**, because with "absent
            means leave it" a null has no second meaning left, and the two readings a caller might
            have in mind are opposites. The one exception is `description`, which is cleared by
            sending `""`.

            **What cannot be written, and why each is refused by name.** A skill of the `extraction`
            type is refused outright — not even its name — because importing one deletes the
            reconciliation data the service has learned from every document a person has reviewed and
            restores it from a key this API does not carry, failing silently when it is absent.
            `models` is refused on a skill whose family this API does not model (the one whose read
            carries `configurationNotModelled`), though its name and description are writable.
            `aiSkillType` cannot be changed, and `models` can neither add nor remove a model: the
            service mints a model's id and has no route for either, so an id the skill does not hold
            is refused and an omitted one is refused rather than read as a deletion.

            **Nothing is written unless everything is accepted**, and every reason is reported at
            once: a caller fixing one field at a time pays a round trip into the remote service per
            attempt.

            **There is no concurrency token.** A skill's `versionId` reads as null — `rdo_id` holds no
            change stamp of any kind — so an update overwrites unconditionally, and `versionId` in
            this body is refused rather than ignored.

            **The response is the skill re-exported**, not this request echoed. It has to be: the
            service's import status is no report of whether anything was stored (a name or description
            write always comes back `NOT_CHANGED` having persisted), and the service normalises what
            it accepts — a model name this site's catalogue does not offer is stored as
            `UnsupportedModel` rather than refused, and only a read shows that.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AISkill | Error]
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
    body: UpdateAISkillRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> AISkill | Error | None:
    """Update an AI skill

     Updates an AI skill's name, description or generative model configuration.

    **Implementation**: Backed by `AiSkillHandler.updateAiSkill()`.

    **This is a patch of an exported definition, not a write to this site.** The skill's whole
    definition is exported from the AI Skills service, the fields the body names are applied to it, and
    the definition is imported back — so a key the body does not name is byte-identical afterwards,
    which is how the configuration this API does not model survives a write to the part it does.
    `UpdateAiSkillRequest` states which fields are writable and why each refusal exists; there is no
    create and no delete, because the service mints a skill and its model ids and neither operation
    exists to route to.

    **Nothing is written unless everything is accepted.** Every reason is reported together in
    `details`, because a caller fixing one field per attempt pays a round trip into the remote service
    each time. A 400 therefore means the skill is untouched.

    **The 200 body is the skill re-exported, not this request echoed.** It has to be: the service's
    import status is no report of whether anything was stored — a name or description write always comes
    back `NOT_CHANGED` having persisted — and the service normalises what it accepts, storing a model
    name this site's catalogue does not offer as `UnsupportedModel` rather than refusing it. Only the
    read shows that.

    **There is no concurrency token**, so a write overwrites unconditionally: `versionId` reads null for
    an AI skill because the remote object's row holds no change stamp, and sending one is refused rather
    than ignored. The owning service does keep a `versionUuid`, and it is no substitute: it rotates only
    for changes that service recognises, and — per the `NOT_CHANGED` above — a name or description write
    is not one of them. That is why the application manifest reports a skill's `modifiedAt` and leaves
    its `versionId` null.

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (UpdateAISkillRequest): Request body for updating an AI skill's name, description or
            generative model configuration.

            **A patch, not a replacement.** The skill's whole definition is exported from the AI
            Skills service, the fields named here are applied to it, and the definition goes back.
            Every key this body does not name survives untouched — which is the only way the
            configuration this API does not model (`learned_mappings`, `featuresEnabled`, `metadata`'s
            reserved version keys, a stored JSON null) outlives a write to the part it does. So an
            omitted field means "leave what is stored", and there is no way to spell "clear it" except
            with a value: **an explicit `null` is refused wherever it appears**, because with "absent
            means leave it" a null has no second meaning left, and the two readings a caller might
            have in mind are opposites. The one exception is `description`, which is cleared by
            sending `""`.

            **What cannot be written, and why each is refused by name.** A skill of the `extraction`
            type is refused outright — not even its name — because importing one deletes the
            reconciliation data the service has learned from every document a person has reviewed and
            restores it from a key this API does not carry, failing silently when it is absent.
            `models` is refused on a skill whose family this API does not model (the one whose read
            carries `configurationNotModelled`), though its name and description are writable.
            `aiSkillType` cannot be changed, and `models` can neither add nor remove a model: the
            service mints a model's id and has no route for either, so an id the skill does not hold
            is refused and an omitted one is refused rather than read as a deletion.

            **Nothing is written unless everything is accepted**, and every reason is reported at
            once: a caller fixing one field at a time pays a round trip into the remote service per
            attempt.

            **There is no concurrency token.** A skill's `versionId` reads as null — `rdo_id` holds no
            change stamp of any kind — so an update overwrites unconditionally, and `versionId` in
            this body is refused rather than ignored.

            **The response is the skill re-exported**, not this request echoed. It has to be: the
            service's import status is no report of whether anything was stored (a name or description
            write always comes back `NOT_CHANGED` having persisted), and the service normalises what
            it accepts — a model name this site's catalogue does not offer is stored as
            `UnsupportedModel` rather than refused, and only a read shows that.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AISkill | Error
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
    body: UpdateAISkillRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[AISkill | Error]:
    """Update an AI skill

     Updates an AI skill's name, description or generative model configuration.

    **Implementation**: Backed by `AiSkillHandler.updateAiSkill()`.

    **This is a patch of an exported definition, not a write to this site.** The skill's whole
    definition is exported from the AI Skills service, the fields the body names are applied to it, and
    the definition is imported back — so a key the body does not name is byte-identical afterwards,
    which is how the configuration this API does not model survives a write to the part it does.
    `UpdateAiSkillRequest` states which fields are writable and why each refusal exists; there is no
    create and no delete, because the service mints a skill and its model ids and neither operation
    exists to route to.

    **Nothing is written unless everything is accepted.** Every reason is reported together in
    `details`, because a caller fixing one field per attempt pays a round trip into the remote service
    each time. A 400 therefore means the skill is untouched.

    **The 200 body is the skill re-exported, not this request echoed.** It has to be: the service's
    import status is no report of whether anything was stored — a name or description write always comes
    back `NOT_CHANGED` having persisted — and the service normalises what it accepts, storing a model
    name this site's catalogue does not offer as `UnsupportedModel` rather than refusing it. Only the
    read shows that.

    **There is no concurrency token**, so a write overwrites unconditionally: `versionId` reads null for
    an AI skill because the remote object's row holds no change stamp, and sending one is refused rather
    than ignored. The owning service does keep a `versionUuid`, and it is no substitute: it rotates only
    for changes that service recognises, and — per the `NOT_CHANGED` above — a name or description write
    is not one of them. That is why the application manifest reports a skill's `modifiedAt` and leaves
    its `versionId` null.

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (UpdateAISkillRequest): Request body for updating an AI skill's name, description or
            generative model configuration.

            **A patch, not a replacement.** The skill's whole definition is exported from the AI
            Skills service, the fields named here are applied to it, and the definition goes back.
            Every key this body does not name survives untouched — which is the only way the
            configuration this API does not model (`learned_mappings`, `featuresEnabled`, `metadata`'s
            reserved version keys, a stored JSON null) outlives a write to the part it does. So an
            omitted field means "leave what is stored", and there is no way to spell "clear it" except
            with a value: **an explicit `null` is refused wherever it appears**, because with "absent
            means leave it" a null has no second meaning left, and the two readings a caller might
            have in mind are opposites. The one exception is `description`, which is cleared by
            sending `""`.

            **What cannot be written, and why each is refused by name.** A skill of the `extraction`
            type is refused outright — not even its name — because importing one deletes the
            reconciliation data the service has learned from every document a person has reviewed and
            restores it from a key this API does not carry, failing silently when it is absent.
            `models` is refused on a skill whose family this API does not model (the one whose read
            carries `configurationNotModelled`), though its name and description are writable.
            `aiSkillType` cannot be changed, and `models` can neither add nor remove a model: the
            service mints a model's id and has no route for either, so an id the skill does not hold
            is refused and an omitted one is refused rather than read as a deletion.

            **Nothing is written unless everything is accepted**, and every reason is reported at
            once: a caller fixing one field at a time pays a round trip into the remote service per
            attempt.

            **There is no concurrency token.** A skill's `versionId` reads as null — `rdo_id` holds no
            change stamp of any kind — so an update overwrites unconditionally, and `versionId` in
            this body is refused rather than ignored.

            **The response is the skill re-exported**, not this request echoed. It has to be: the
            service's import status is no report of whether anything was stored (a name or description
            write always comes back `NOT_CHANGED` having persisted), and the service normalises what
            it accepts — a model name this site's catalogue does not offer is stored as
            `UnsupportedModel` rather than refused, and only a read shows that.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AISkill | Error]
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
    body: UpdateAISkillRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> AISkill | Error | None:
    """Update an AI skill

     Updates an AI skill's name, description or generative model configuration.

    **Implementation**: Backed by `AiSkillHandler.updateAiSkill()`.

    **This is a patch of an exported definition, not a write to this site.** The skill's whole
    definition is exported from the AI Skills service, the fields the body names are applied to it, and
    the definition is imported back — so a key the body does not name is byte-identical afterwards,
    which is how the configuration this API does not model survives a write to the part it does.
    `UpdateAiSkillRequest` states which fields are writable and why each refusal exists; there is no
    create and no delete, because the service mints a skill and its model ids and neither operation
    exists to route to.

    **Nothing is written unless everything is accepted.** Every reason is reported together in
    `details`, because a caller fixing one field per attempt pays a round trip into the remote service
    each time. A 400 therefore means the skill is untouched.

    **The 200 body is the skill re-exported, not this request echoed.** It has to be: the service's
    import status is no report of whether anything was stored — a name or description write always comes
    back `NOT_CHANGED` having persisted — and the service normalises what it accepts, storing a model
    name this site's catalogue does not offer as `UnsupportedModel` rather than refusing it. Only the
    read shows that.

    **There is no concurrency token**, so a write overwrites unconditionally: `versionId` reads null for
    an AI skill because the remote object's row holds no change stamp, and sending one is refused rather
    than ignored. The owning service does keep a `versionUuid`, and it is no substitute: it rotates only
    for changes that service recognises, and — per the `NOT_CHANGED` above — a name or description write
    is not one of them. That is why the application manifest reports a skill's `modifiedAt` and leaves
    its `versionId` null.

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (UpdateAISkillRequest): Request body for updating an AI skill's name, description or
            generative model configuration.

            **A patch, not a replacement.** The skill's whole definition is exported from the AI
            Skills service, the fields named here are applied to it, and the definition goes back.
            Every key this body does not name survives untouched — which is the only way the
            configuration this API does not model (`learned_mappings`, `featuresEnabled`, `metadata`'s
            reserved version keys, a stored JSON null) outlives a write to the part it does. So an
            omitted field means "leave what is stored", and there is no way to spell "clear it" except
            with a value: **an explicit `null` is refused wherever it appears**, because with "absent
            means leave it" a null has no second meaning left, and the two readings a caller might
            have in mind are opposites. The one exception is `description`, which is cleared by
            sending `""`.

            **What cannot be written, and why each is refused by name.** A skill of the `extraction`
            type is refused outright — not even its name — because importing one deletes the
            reconciliation data the service has learned from every document a person has reviewed and
            restores it from a key this API does not carry, failing silently when it is absent.
            `models` is refused on a skill whose family this API does not model (the one whose read
            carries `configurationNotModelled`), though its name and description are writable.
            `aiSkillType` cannot be changed, and `models` can neither add nor remove a model: the
            service mints a model's id and has no route for either, so an id the skill does not hold
            is refused and an omitted one is refused rather than read as a deletion.

            **Nothing is written unless everything is accepted**, and every reason is reported at
            once: a caller fixing one field at a time pays a round trip into the remote service per
            attempt.

            **There is no concurrency token.** A skill's `versionId` reads as null — `rdo_id` holds no
            change stamp of any kind — so an update overwrites unconditionally, and `versionId` in
            this body is refused rather than ignored.

            **The response is the skill re-exported**, not this request echoed. It has to be: the
            service's import status is no report of whether anything was stored (a name or description
            write always comes back `NOT_CHANGED` having persisted), and the service normalises what
            it accepts — a model name this site's catalogue does not offer is stored as
            `UnsupportedModel` rather than refused, and only a read shows that.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AISkill | Error
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            client=client,
            body=body,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
