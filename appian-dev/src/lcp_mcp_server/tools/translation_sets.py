"""Translation Sets and Translation Strings MCP tools."""

from typing import Annotated

from lcp_api_plugin_client.api.applications import list_application_translation_sets
from lcp_api_plugin_client.api.translation_locales import list_translation_locales
from lcp_api_plugin_client.api.translation_sets import (
    create_translation_set,
    delete_translation_set,
    get_translation_set_by_uuid,
    list_translation_sets,
    update_translation_set,
    list_translation_strings,
    create_translation_strings,
    update_translation_strings,
    update_translation_string,
    delete_translation_string,
)
from lcp_api_plugin_client.models.create_translation_set_request import (
    CreateTranslationSetRequest,
)
from lcp_api_plugin_client.models.update_translation_set_request import (
    UpdateTranslationSetRequest,
)
from lcp_api_plugin_client.models.create_translation_string_request import (
    CreateTranslationStringRequest,
)
from lcp_api_plugin_client.models.update_translation_string_request import (
    UpdateTranslationStringRequest as UpdateTranslationStringRequestBulk,
)
from lcp_api_plugin_client.types import UNSET
from mcp.types import ToolAnnotations
from pydantic import BeforeValidator, Field

from . import _safe_to_dict, tool_error, unwrap_response, _coerce_json_str_to_dict, _coerce_json_str_to_list


def register_tools(mcp, client):
    @mcp.tool(
        meta={"object_type": "Translation Set", "action_type": "GET"},
        annotations=ToolAnnotations(
            title="List Translation Locales",
            readOnlyHint=True,
            destructiveHint=False,
            idempotentHint=True,
            openWorldHint=False,
        ),
    )
    async def listTranslationLocales() -> dict:
        """List all translation locales available in the Appian environment.

        Returns IETF language tags (e.g. "en-US", "fr-FR") and their internal IDs.
        Call this first to discover available locale tags before creating or updating
        translation sets.
        """
        try:
            resp = await list_translation_locales.asyncio_detailed(client=client)
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Translation Set", "action_type": "GET"},
        annotations=ToolAnnotations(
            title="List Translation Sets",
            readOnlyHint=True,
            destructiveHint=False,
            idempotentHint=True,
            openWorldHint=False,
        ),
    )
    async def listTranslationSets(
        appUuid: str | None = None,
        query: str | None = None,
        limit: int = 50,
        offset: int = 0,
    ) -> dict:
        """List Appian translation sets with optional filtering. Use appUuid to scope to an application."""
        try:
            if appUuid:
                resp = await list_application_translation_sets.asyncio_detailed(
                    app_uuid=appUuid,
                    client=client,
                    query=query or UNSET,
                    limit=limit,
                    offset=offset,
                )
            else:
                resp = await list_translation_sets.asyncio_detailed(
                    client=client,
                    query=query or UNSET,
                    limit=limit,
                    offset=offset,
                )
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Translation Set", "action_type": "GET"},
        annotations=ToolAnnotations(
            title="Get Translation Set",
            readOnlyHint=True,
            destructiveHint=False,
            idempotentHint=True,
            openWorldHint=False,
        ),
    )
    async def getTranslationSet(uuid: str) -> dict:
        """Get a single Appian translation set by UUID.

        Returns full detail including uuid, name, description, defaultLocale,
        enabledLocales, versionUuid, and stringCount.
        """
        try:
            resp = await get_translation_set_by_uuid.asyncio_detailed(
                uuid=uuid, client=client
            )
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Translation Set", "action_type": "CREATE"},
        annotations=ToolAnnotations(
            title="Create Translation Set",
            readOnlyHint=False,
            destructiveHint=False,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def createTranslationSet(
        name: str,
        defaultLocale: Annotated[
            str,
            Field(
                description="IETF language tag of the default locale (e.g. 'en-US'). "
                "Must be one of the tags returned by listTranslationLocales. "
                "Must also be included in enabledLocales."
            ),
        ],
        enabledLocales: Annotated[
            list[str],
            Field(
                description="List of enabled locale IETF tags (e.g. ['en-US', 'fr-FR']). "
                "Must include defaultLocale."
            ),
        ],
        description: str | None = None,
        appUuid: Annotated[
            str | None,
            Field(
                description="UUID of the application to add this translation set to (optional). "
                "When provided, the set is created and automatically added to the application "
                "with inherited security."
            ),
        ] = None,
        security: Annotated[
            dict | None,
            BeforeValidator(_coerce_json_str_to_dict),
            Field(
                description="Optional security role map. If omitted, the creating user is set as "
                "administrator (platform default). To match UI behaviour, provide group-based security. "
                "Format: {\"roles\": [{\"roleName\": \"administrator\", \"groupUuids\": [\"<uuid>\"]}, "
                "{\"roleName\": \"editor\", \"groupUuids\": []}, "
                "{\"roleName\": \"viewer\", \"groupUuids\": [\"<uuid>\"]}]}. "
                "Valid role names: administrator, editor, viewer."
            ),
        ] = None,
    ) -> dict:
        """Create a new Appian translation set.

        The defaultLocale must be an IETF tag from listTranslationLocales.
        enabledLocales must include the defaultLocale.
        Optionally pass appUuid to add the set to an application immediately.
        Optionally pass security to set group-based role map matching UI behaviour.
        After creation, use createTranslationString to add strings.
        """
        try:
            body = CreateTranslationSetRequest.from_dict({
                "name": name,
                "defaultLocale": defaultLocale,
                "enabledLocales": enabledLocales,
                "description": description,
                "appUuid": appUuid,
                "security": security,
            })
            resp = await create_translation_set.asyncio_detailed(
                client=client, body=body
            )
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Translation Set", "action_type": "UPDATE"},
        annotations=ToolAnnotations(
            title="Update Translation Set",
            readOnlyHint=False,
            destructiveHint=False,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def updateTranslationSet(
        uuid: str,
        name: str | None = None,
        description: str | None = None,
        enabledLocales: Annotated[
            list[str] | None,
            Field(
                description="Replacement list of enabled locale IETF tags. Must include "
                "the current defaultLocale. WARNING: removing a locale deletes all "
                "translated values for that locale."
            ),
        ] = None,
        versionUuid: Annotated[
            str | None,
            Field(
                description=(
                    "Concurrency token. Pass the versionUuid read from getTranslationSet: the "
                    "update is refused with an error if the set changed in the meantime. If "
                    "omitted, the update overwrites whatever is there now, silently clobbering "
                    "any concurrent change."
                )
            ),
        ] = None,
    ) -> dict:
        """Update an existing Appian translation set. Only provided fields are changed.

        The defaultLocale cannot be changed after creation — omit it from requests.
        WARNING: Removing a locale from enabledLocales permanently deletes all translated
        values for that locale.
        """
        try:
            payload = {}
            if name is not None:
                payload["name"] = name
            if description is not None:
                payload["description"] = description
            if enabledLocales is not None:
                payload["enabledLocales"] = enabledLocales
            if versionUuid is not None:
                payload["versionUuid"] = versionUuid
            body = UpdateTranslationSetRequest.from_dict(payload)
            resp = await update_translation_set.asyncio_detailed(
                uuid=uuid, client=client, body=body
            )
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Translation Set", "action_type": "DELETE"},
        annotations=ToolAnnotations(
            title="Delete Translation Set",
            readOnlyHint=False,
            destructiveHint=True,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def deleteTranslationSet(uuid: str) -> str:
        """Permanently delete an Appian translation set and all its translation strings.

        WARNING: This action cannot be undone. All translation strings within the set
        will also be deleted.
        """
        try:
            resp = await delete_translation_set.asyncio_detailed(
                uuid=uuid, client=client
            )
            unwrap_response(resp)
            return "Deleted successfully"
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Translation Set", "action_type": "GET"},
        annotations=ToolAnnotations(
            title="List Translation Strings",
            readOnlyHint=True,
            destructiveHint=False,
            idempotentHint=True,
            openWorldHint=False,
        ),
    )
    async def listTranslationStrings(
        setUuid: Annotated[str, Field(description="Translation set UUID (from listTranslationSets)")],
        query: str | None = None,
        limit: int = 50,
        offset: int = 0,
    ) -> dict:
        """List translation strings in a translation set with optional query filtering."""
        try:
            resp = await list_translation_strings.asyncio_detailed(
                uuid=setUuid,
                client=client,
                query=query or UNSET,
                limit=limit,
                offset=offset,
            )
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Translation Set", "action_type": "CREATE"},
        annotations=ToolAnnotations(
            title="Create Translation String",
            readOnlyHint=False,
            destructiveHint=False,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def createTranslationString(
        setUuid: Annotated[str, Field(description="Translation set UUID (from listTranslationSets)")],
        description: Annotated[
            str,
            Field(
                description="Developer-facing label used in translation!Key() SAIL expressions "
                "(e.g. 'Submit Button', 'Error Message'). Must be unique within the set."
            ),
        ],
        values: Annotated[
            dict,
            BeforeValidator(_coerce_json_str_to_dict),
            Field(
                description="Map of locale IETF tag to translated text "
                "(e.g. {'en-US': 'Submit', 'fr-FR': 'Soumettre'}). "
                "The default locale value is required. "
                "Variables like {name} are auto-extracted from the text."
            ),
        ],
        translatorNotes: Annotated[
            str | None,
            Field(description="Optional note shown to translators for context."),
        ] = None,
    ) -> dict:
        """Create a single translation string in a translation set.

        The description is the developer-facing label used in translation!Key() SAIL expressions.
        The values map must include a value for the set's default locale.
        Variables like {name} in the text are automatically extracted.
        Use createTranslationStrings to create multiple strings at once.
        """
        try:
            body = [CreateTranslationStringRequest.from_dict({
                "description": description,
                "values": values,
                "translatorNotes": translatorNotes,
            })]
            resp = await create_translation_strings.asyncio_detailed(
                uuid=setUuid, client=client, body=body
            )
            result = unwrap_response(resp)
            item = result[0] if isinstance(result, list) and result else result
            return _safe_to_dict(item)
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Translation Set", "action_type": "CREATE"},
        annotations=ToolAnnotations(
            title="Create Translation Strings",
            readOnlyHint=False,
            destructiveHint=False,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def createTranslationStrings(
        setUuid: Annotated[str, Field(description="Translation set UUID (from listTranslationSets)")],
        strings: Annotated[
            list[dict],
            BeforeValidator(_coerce_json_str_to_list),
            Field(
                description="Array of translation string objects, each with: "
                "'description' (required), 'values' (required, map of locale tag to text), "
                "'translatorNotes' (optional). "
                "All items are validated upfront; persisted individually."
            ),
        ],
    ) -> list:
        """Create multiple translation strings in a translation set.

        Each item requires 'description' and 'values' (map of locale tag to text).
        The default locale value is required for every item.
        All items are validated upfront before any are persisted.
        """
        try:
            body = [CreateTranslationStringRequest.from_dict(s) for s in strings]
            resp = await create_translation_strings.asyncio_detailed(
                uuid=setUuid, client=client, body=body
            )
            result = unwrap_response(resp)
            if isinstance(result, list):
                return [_safe_to_dict(r) for r in result]
            return [_safe_to_dict(result)]
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Translation Set", "action_type": "UPDATE"},
        annotations=ToolAnnotations(
            title="Update Translation Strings",
            readOnlyHint=False,
            destructiveHint=False,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def updateTranslationStrings(
        setUuid: Annotated[str, Field(description="Translation set UUID (from listTranslationSets)")],
        strings: Annotated[
            list[dict],
            BeforeValidator(_coerce_json_str_to_list),
            Field(
                description="Array of translation string objects to update. "
                "Each item requires 'uuid' (the string to update), 'description', and 'values'. "
                "The default locale value is required for every item. "
                "All items are validated upfront; persisted individually."
            ),
        ],
    ) -> list:
        """Update multiple translation strings in a translation set.

        Each item must include 'uuid' identifying the string to update, plus 'description' and 'values'.
        The default locale value is required. All items are validated upfront before any are persisted.
        """
        try:
            body = [UpdateTranslationStringRequestBulk.from_dict(s) for s in strings]
            resp = await update_translation_strings.asyncio_detailed(
                uuid=setUuid, client=client, body=body
            )
            result = unwrap_response(resp)
            if isinstance(result, list):
                return [_safe_to_dict(r) for r in result]
            return [_safe_to_dict(result)]
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Translation Set", "action_type": "UPDATE"},
        annotations=ToolAnnotations(
            title="Update Translation String",
            readOnlyHint=False,
            destructiveHint=False,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def updateTranslationString(
        setUuid: Annotated[str, Field(description="Translation set UUID (from listTranslationSets)")],
        stringUuid: Annotated[str, Field(description="Translation string UUID (from listTranslationStrings)")],
        description: Annotated[
            str,
            Field(description="Developer-facing label for this translation string."),
        ],
        values: Annotated[
            dict,
            BeforeValidator(_coerce_json_str_to_dict),
            Field(
                description="Map of locale IETF tag to translated text. "
                "Default locale value is required. Uses replace-all semantics — "
                "locales not included are removed."
            ),
        ],
        translatorNotes: Annotated[
            str | None,
            Field(description="Optional note shown to translators for context."),
        ] = None,
    ) -> dict:
        """Update a single translation string (replace-all semantics).

        All fields are replaced. The description and values map (including default locale value)
        are required. Locales not included in values are removed.
        """
        try:
            body = CreateTranslationStringRequest.from_dict({
                "description": description,
                "values": values,
                "translatorNotes": translatorNotes,
            })
            resp = await update_translation_string.asyncio_detailed(
                uuid=setUuid, string_uuid=stringUuid, client=client, body=body
            )
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Translation Set", "action_type": "DELETE"},
        annotations=ToolAnnotations(
            title="Delete Translation String",
            readOnlyHint=False,
            destructiveHint=True,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def deleteTranslationString(
        setUuid: Annotated[str, Field(description="Translation set UUID (from listTranslationSets)")],
        stringUuid: Annotated[str, Field(description="Translation string UUID (from listTranslationStrings)")],
    ) -> str:
        """Permanently delete a single translation string from a translation set."""
        try:
            resp = await delete_translation_string.asyncio_detailed(
                uuid=setUuid, string_uuid=stringUuid, client=client
            )
            unwrap_response(resp)
            return "Deleted successfully"
        except Exception as e:
            raise tool_error(e) from e
