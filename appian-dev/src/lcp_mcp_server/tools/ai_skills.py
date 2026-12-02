"""AI Skills domain MCP tools."""

from typing import Annotated

from composer_logging import get_logger
from lcp_api_plugin_client.types import UNSET as PLUGIN_UNSET
from lcp_client.api.design_objects_ai_skills import (
    get_ai_skill,
)
from lcp_client.models.error_response import ErrorResponse
from lcp_client.types import UNSET
from mcp.types import ToolAnnotations
from pydantic import BeforeValidator, Field

from . import (
    LCPResponseError,
    _coerce_json_str_to_list,
    _safe_to_dict,
    tool_error,
    unwrap_response,
)
from .models import AiSkillModelPatch

logger = get_logger(__name__)

# App-scoped AI skill listing is plugin-backed and optional: the operation is
# absent from lcp-api-via-plugin 1.0.77. Importing it unconditionally at module
# scope took the whole MCP server down with an ImportError (ai_skills is pulled
# in by ai_agents, objects and robotic_tasks, and therefore by server.py), which
# left developer-copilot discovering zero LCP tools. Degrade to site-wide
# listing instead, and pick the endpoint back up automatically if a later plugin
# release restores it.
try:
    from lcp_api_plugin_client.api.applications import list_application_ai_skills
except ImportError:  # pragma: no cover - depends on the generated SDK
    list_application_ai_skills = None

# Guarded for the same reason, and the reason is local rather than remote: the three clients
# are generated from the specs in this repo and are not checked in, so a tree whose
# generate-sdk.sh has not been re-run since PUT /ai-skills/{uuid} landed has no such module.
# updateAiSkill is still registered in that case and refuses by naming the cause — a tool that
# vanished would be read as "this site cannot write AI skills", which is a different fact.
try:
    from lcp_api_plugin_client.api.ai_skills import update_ai_skill
    from lcp_api_plugin_client.models.update_ai_skill_model import UpdateAISkillModel
    from lcp_api_plugin_client.models.update_ai_skill_request import UpdateAISkillRequest
except ImportError:  # pragma: no cover - depends on the generated SDK
    update_ai_skill = None
    UpdateAISkillModel = None
    UpdateAISkillRequest = None

# X-Appian-Api-Version is required on every native LCP endpoint, and the platform
# matches it exactly: a missing or empty value is a 400 ("Missing required
# header"), and an unrecognised one is a 400 ("Invalid ... header value"). There
# is no "latest" and no default -- the only values accepted are a YYYY-MM-DD
# release, "unreleased", or "beta" as a deprecated alias for "unreleased"
# (rewritten server-side; its removal is tracked by LCP-56380).
#
# So "beta" is deliberate but temporary: it is the only value that needs no
# knowledge of which versions the target site carries. Pinning a date instead
# means first asking the site, via the unversioned GET /lcp/api/versions, which
# releases it still carries -- and we have no version negotiation yet.
#
# The cost of the shortcut is that these calls hit the in-development API while
# the SDK is generated from a pinned release (LCP_SPEC_VERSION in
# generate-sdk.sh), so the two can drift. When we implement version support,
# send a dated release matching that spec and drop this constant.
#
# Verified against juan-dc-dev: no header / "" / "latest" -> 400; "beta",
# "unreleased" and dated releases -> 200.
_API_VERSION = "beta"


def _unwrap_lcp_response(response):
    """Extract parsed result from an LCP client response, raising on errors."""
    from http import HTTPStatus

    def _http_status():
        return response.status_code.value if isinstance(response.status_code, HTTPStatus) else int(response.status_code)

    if response.parsed is not None:
        if isinstance(response.parsed, ErrorResponse):
            detail = response.parsed.detail if not isinstance(response.parsed.detail, type(UNSET)) else ""
            title = response.parsed.title if not isinstance(response.parsed.title, type(UNSET)) else "API error"
            msg = f"{title}: {detail}" if detail else title
            # RFC 9457 makes every field optional; a non-conformant error body
            # (e.g. {"error": "..."} on a 401) parses with status UNSET. Fall
            # back to the real HTTP status so the message never leaks an Unset.
            status = response.parsed.status if not isinstance(response.parsed.status, type(UNSET)) else _http_status()
            raise LCPResponseError(status, "application/problem+json", msg)
        return response.parsed

    status_code = _http_status()
    # A 2xx with no body is a successful void response (e.g. a delete), not something we
    # failed to parse. Same guard as tools/__init__.py's unwrap_response.
    if 200 <= status_code < 300 and not response.content.strip():
        return None

    content_type = response.headers.get("content-type", "unknown")
    body_preview = response.content.decode(errors="replace")[:200]
    raise LCPResponseError(status_code, content_type, body_preview)


def register_tools(mcp, client, plugin_client):
    @mcp.tool(
        meta={"object_type": "AI Skill", "action_type": "GET"},
        annotations=ToolAnnotations(
            title="List AI Skills",
            readOnlyHint=True,
            destructiveHint=False,
            idempotentHint=True,
            openWorldHint=False,
        ),
    )
    async def listAiSkills(
        appUuid: Annotated[
            str,
            Field(
                description="Application UUID to scope the AI skill list to. Required: the "
                "environment-wide AI skill list is served only by the native LCP API, which "
                "Dev MCP cannot authenticate to, so a scope is always needed."
            ),
        ],
        name: str | None = None,
        limit: int = 50,
        offset: int = 0,
    ) -> dict:
        """List Appian AI skills in an application, with optional name filtering."""
        try:
            if list_application_ai_skills is None:
                raise RuntimeError(
                    "This site's LCP plugin does not expose "
                    "GET /applications/{appUuid}/ai-skills. Update the plugin to a version "
                    "that supports app-scoped AI skill listing."
                )
            resp = await list_application_ai_skills.asyncio_detailed(
                app_uuid=appUuid,
                query=name or PLUGIN_UNSET,
                limit=limit,
                offset=offset,
                client=plugin_client,
            )
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "AI Skill", "action_type": "GET"},
        annotations=ToolAnnotations(
            title="Get AI Skill",
            readOnlyHint=True,
            destructiveHint=False,
            idempotentHint=True,
            openWorldHint=False,
        ),
    )
    async def getAiSkill(uuid: str) -> dict:
        """Get a single Appian AI skill by UUID."""
        try:
            resp = await get_ai_skill.asyncio_detailed(
                uuid=uuid,
                client=client,
                x_appian_api_version=_API_VERSION,
            )
            return _safe_to_dict(_unwrap_lcp_response(resp))
        except Exception as e:
            raise tool_error(e) from e

    # No write checkpoint: an AI skill is not one of the types the checkpoint service
    # snapshots, and it has no version token to record either — see the versionId note
    # below. Calling the helpers anyway would read as support for a rollback that does
    # not exist.
    @mcp.tool(
        meta={"object_type": "AI Skill", "action_type": "UPDATE"},
        annotations=ToolAnnotations(
            title="Update AI Skill",
            readOnlyHint=False,
            destructiveHint=False,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def updateAiSkill(
        uuid: str,
        name: str | None = None,
        description: Annotated[
            str | None,
            Field(
                description="The new description. Omit to keep the stored one; pass \"\" to "
                "clear it. A null is refused, because with omission meaning 'leave it' a null "
                "would be ambiguous between the two."
            ),
        ] = None,
        models: Annotated[
            list[AiSkillModelPatch] | None,
            BeforeValidator(_coerce_json_str_to_list),
            Field(
                description="Model configurations to patch, each naming one the skill already "
                "holds by its id. Name the whole set: an omitted model is refused rather than "
                "read as a deletion, since no route removes a model from a skill. Omit models "
                "entirely for a name-or-description-only write."
            ),
        ] = None,
    ) -> dict:
        """Update an Appian AI skill's name, description or generative model configuration.

        This patches the definition the AI Skills service exports rather than replacing it, so
        every key not named here survives byte-identical — which is the only way the parts of a
        skill this API does not model outlive a write to the parts it does. Omitting a field
        means "leave what is stored"; there is no null anywhere in this body.

        Read the skill first (getAiSkill, or POST /objects/batch through getObjects) and send
        back the ids you find. A model's id is minted by the service: an id the skill does not
        hold cannot be created by sending it, and there is no route that adds or removes a model.

        Not writable, and refused rather than ignored: aiSkillType (the family decides the shape
        of the configuration), and versionId (always null for an AI skill — the remote object's
        row holds no change stamp, so this write overwrites unconditionally and there is no token
        to check). A document extraction skill is refused outright, not even its name, because
        importing one destroys the reconciliation data the service has learned from every
        document a person has reviewed.

        Nothing is written unless everything is accepted, and every reason comes back together.
        The result is the skill re-exported, not this request echoed: the service normalises what
        it accepts — a model name this site's catalogue does not offer is stored as
        UnsupportedModel rather than refused — so compare the result against what you sent.
        """
        try:
            if update_ai_skill is None:
                raise RuntimeError(
                    "This server's generated plugin client has no PUT /ai-skills/{uuid}: it "
                    "predates the route. Re-run service-components/lcp-mcp-server/"
                    "scripts/generate-sdk.sh, which regenerates all three clients from the "
                    "specs in openapi/, and restart. Reading AI skills is unaffected."
                )
            body = UpdateAISkillRequest(
                name=name if name is not None else PLUGIN_UNSET,
                description=description if description is not None else PLUGIN_UNSET,
                models=[
                    UpdateAISkillModel.from_dict(m.model_dump(exclude_none=True))
                    for m in models
                ]
                if models is not None
                else PLUGIN_UNSET,
            )
            resp = await update_ai_skill.asyncio_detailed(
                uuid=uuid,
                client=plugin_client,
                body=body,
            )
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e
