"""Interfaces domain MCP tools."""

import os
from typing import Annotated

from fastmcp.exceptions import ToolError
from lcp_api_plugin_client.api.applications import list_application_interfaces
from lcp_api_plugin_client.api.interfaces import (
    create_interface,
    create_interface_test_case,
    delete_interface,
    delete_interface_test_case,
    get_interface,
    get_interface_test_case,
    list_interface_test_cases,
    list_interfaces,
    run_all_interface_test_cases,
    run_interface_test_case,
    test_interface,
    update_interface,
    update_interface_test_case,
)
from lcp_api_plugin_client.models.create_interface_request import CreateInterfaceRequest
from lcp_api_plugin_client.models.create_interface_request_test_inputs_item import (
    CreateInterfaceRequestTestInputsItem,
)
from lcp_api_plugin_client.models.create_test_case_request import CreateTestCaseRequest
from lcp_api_plugin_client.models.test_rule_request import TestRuleRequest
from lcp_api_plugin_client.models.typed_input import TypedInput as SdkTypedInput
from lcp_api_plugin_client.models.update_interface_request import UpdateInterfaceRequest
from lcp_api_plugin_client.models.update_interface_request_test_inputs_item import (
    UpdateInterfaceRequestTestInputsItem,
)
from lcp_api_plugin_client.types import UNSET
from pydantic import BeforeValidator, Field

from . import (
    VersionIdGuard,
    _coerce_json_str_to_list,
    _safe_to_dict,
    resolve_expression,
    tool_error,
    unwrap_response,
    write_back_expression,
    write_expression_to_path,
)
from ..metrics import record_inline_sail_rejected
from ..tool_checkpoints import (
    checkpoint_before_write,
    checkpoint_after_write,
    inject_checkpoint_uuids,
)
from .models import TypedInput, TestInput
from mcp.types import ToolAnnotations


async def _get_version_id(uuid: str, client) -> str | None:
    resp = await get_interface.asyncio_detailed(uuid=uuid, client=client)
    return _safe_to_dict(unwrap_response(resp)).get("versionId")


def register_tools(mcp, client, *, enforce_generate_interface_sail: bool = True):
    """Register the Interfaces tools.

    ``enforce_generate_interface_sail`` gates the inline-SAIL guard below. It is
    True on the external server (the dc agent's mount) and False on the internal
    server (sub-agent-only, used by sail-mcp's own pipeline via lcp_client()),
    so the pipeline's legitimate ``updateInterface(expression=...)`` saves are
    never rejected while the agent's bypass is.
    """

    def _reject_inline_sail_in_pipeline_mode(tool: str, expression) -> None:
        """In pipeline mode, interface SAIL must go through generate_interface_sail.

        A createInterface/updateInterface carrying an inline ``expression`` skips
        that pipeline (steering, validators, run capture), so reject it with a
        structured error rather than let the write through. Enforced only on the
        external mount (see ``enforce_generate_interface_sail``); gated on
        SAIL_MCP_ENABLED so non-pipeline mode still writes inline SAIL as before.
        """
        if (
            enforce_generate_interface_sail
            and expression
            and str(expression).strip()
            and os.getenv("SAIL_MCP_ENABLED", "false").lower() == "true"
        ):
            record_inline_sail_rejected(tool)
            raise ToolError(
                f"{tool} must not set an inline 'expression' in pipeline mode "
                "(SAIL_MCP_ENABLED=true). Create the interface without an expression, "
                "then call generate_interface_sail to produce and save the SAIL — it "
                "runs the steering and validators an inline write would skip."
            )

    @mcp.tool(
        meta={"object_type": "Interface", "action_type": "GET"},
        annotations=ToolAnnotations(
            title="List Interfaces",
            readOnlyHint=True,
            destructiveHint=False,
            idempotentHint=True,
            openWorldHint=False,
        ),
    )
    async def listInterfaces(
        appUuid: str,
        query: str | None = None,
        limit: int = 50,
        offset: int = 0,
    ) -> dict:
        """List Appian interfaces with optional filtering. Use appUuid to scope to an application."""
        try:
            if appUuid:
                resp = await list_application_interfaces.asyncio_detailed(
                    app_uuid=appUuid,
                    client=client,
                    query=query or UNSET,
                    limit=limit,
                    offset=offset,
                )
            else:
                resp = await list_interfaces.asyncio_detailed(
                    client=client,
                    query=query or UNSET,
                    limit=limit,
                    offset=offset,
                )
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Interface", "action_type": "GET"},
        annotations=ToolAnnotations(
            title="Get Interface",
            readOnlyHint=True,
            destructiveHint=False,
            idempotentHint=True,
            openWorldHint=False,
        ),
    )
    async def getInterface(
        uuid: str,
        expressionFilePath: Annotated[
            str | None,
            Field(
                description="Absolute path where the expression body will be written. "
                "When provided, the expression is saved to this file and stripped from the response. "
                "Omit to include the expression inline in the response."
            ),
        ] = None,
        version: Annotated[
            str | None,
            Field(
                description="Retrieve a past version instead of the current one. Pass a "
                "`version` token from listObjectVersions verbatim. Omit for the current version."
            ),
        ] = None,
    ) -> dict:
        """Get a single Appian interface by UUID.

        Writes the expression body to expressionFilePath and strips it from the
        response. Edit the file directly, then pass the path to updateInterface.

        Pass `version` (a token from listObjectVersions) to retrieve a past version;
        the result can be re-saved via updateInterface to restore that configuration.
        """
        try:
            resp = await get_interface.asyncio_detailed(uuid=uuid, client=client, version=version if version else UNSET)
            result = _safe_to_dict(unwrap_response(resp))
            if expressionFilePath:
                expression = result.get("expression")
                if expression:
                    write_expression_to_path(expressionFilePath, expression)
                    result["expressionFilePath"] = expressionFilePath
                result.pop("expression", None)
            return result
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Interface", "action_type": "CREATE"},
        annotations=ToolAnnotations(
            title="Create Interface",
            readOnlyHint=False,
            destructiveHint=False,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def createInterface(
        name: str,
        appUuid: Annotated[
            str | None,
            Field(
                description="Application UUID (see listApplications). Auto-adds created object to the app and applies the app's default security, selecting an appropriate Rules and Constants folder. Either appUuid or parentFolderUuid must be provided."
            ),
        ] = None,
        parentFolderUuid: Annotated[
            str | None,
            Field(
                description="UUID of the parent Rules and Constants folder. Takes precedence over appUuid for folder selection. Either appUuid or parentFolderUuid must be provided."
            ),
        ] = None,
        expressionFilePath: Annotated[
            str | None,
            Field(
                description="Absolute path to the local file containing the SAIL expression. "
                "Write the SAIL expression to this file before calling createInterface. "
                "The file content is submitted as the interface expression."
            ),
        ] = None,
        expression: Annotated[
            str | None,
            Field(
                description="Inline SAIL expression string. Use expressionFilePath instead for "
                "non-trivial expressions — it enables efficient editing on validation failure."
            ),
        ] = None,
        description: str | None = None,
        inputs: Annotated[list[TypedInput] | None, BeforeValidator(_coerce_json_str_to_list)] = None,
        testInputs: Annotated[
            list[TestInput] | None,
            BeforeValidator(_coerce_json_str_to_list),
            Field(
                description="Required when the interface declares inputs: provide a value for at least one input (any input you leave out is tested as null), saved as the interface's Default test case. Without them the create is rejected. Not needed for an interface with no inputs. Once saved, these become the default test values used on subsequent updates."
            ),
        ] = None,
    ) -> dict:
        """Create a new Appian interface.

        Provide either appUuid (to auto-select the app's Rules and Constants folder) or
        parentFolderUuid (to target a specific folder). If both are given, parentFolderUuid wins.

        Write the SAIL expression to a local file first, then pass its path as
        expressionFilePath. The file content is submitted as the interface expression.

        Input types can be built-in (e.g. "Text", "Number (Integer)", "Boolean") or
        developer-defined — use the typeReference string from getRecordType for record types.
        Provide inputs alongside expression so that ri! references validate correctly.

        testInputs are required when the interface declares inputs: the create is rejected
        without them. Supply a value for at least one input; any input left out is tested as
        null. They are saved as the interface's Default test case and also used to validate with
        real values instead of nulls. An interface with no inputs needs none.

        On validation failure, fix the file and call updateInterface with the same path.
        """
        if not appUuid and not parentFolderUuid:
            raise ToolError("Either appUuid or parentFolderUuid must be provided.")
        _reject_inline_sail_in_pipeline_mode("createInterface", expression)
        try:
            resolved_expression = resolve_expression(expression, expressionFilePath)

            body = CreateInterfaceRequest(
                name=name,
                app_uuid=appUuid or UNSET,
                parent_folder_uuid=parentFolderUuid or UNSET,
                description=description or UNSET,
                expression=resolved_expression or UNSET,
                inputs=[SdkTypedInput.from_dict(i.model_dump(exclude_none=True)) for i in inputs]
                if inputs is not None
                else UNSET,
                test_inputs=[
                    CreateInterfaceRequestTestInputsItem.from_dict(
                        {
                            k: v
                            for k, v in {"name": ti.name, "value": ti.value, "type": ti.type}.items()
                            if v is not None
                        }
                    )
                    for ti in testInputs
                ]
                if testInputs is not None
                else UNSET,
            )
            resp = await create_interface.asyncio_detailed(client=client, body=body)
            result = _safe_to_dict(unwrap_response(resp))
            created_uuid = result.get("uuid")
            status_ckpt = await checkpoint_after_write("Interface", created_uuid) if created_uuid else None
            write_back_expression(expressionFilePath, resolved_expression, result)
            if expressionFilePath:
                result["expressionFilePath"] = expressionFilePath
                result.pop("expression", None)
            return inject_checkpoint_uuids(result, None, status_ckpt)
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Interface", "action_type": "UPDATE"},
        annotations=ToolAnnotations(
            title="Update Interface",
            readOnlyHint=False,
            destructiveHint=False,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def updateInterface(
        uuid: str,
        expressionFilePath: Annotated[
            str | None,
            Field(
                description="Absolute path to the local file containing the SAIL expression. "
                "Edit the file from getInterface or createInterface, then pass the same path here. "
                "The file content is read and submitted as the expression; the saved expression is written "
                "back to the file and left out of the response."
            ),
        ] = None,
        expression: Annotated[
            str | None,
            Field(
                description="Inline SAIL expression string. Use expressionFilePath instead for "
                "non-trivial expressions — it enables efficient editing on validation failure."
            ),
        ] = None,
        name: str | None = None,
        description: str | None = None,
        inputs: Annotated[
            list[TypedInput] | None,
            BeforeValidator(_coerce_json_str_to_list),
            Field(
                description="Replaces the interface's whole rule-input set. Omit it to leave the "
                "existing inputs unchanged; pass an empty list to remove them all. When you do "
                "pass it, pass the complete set."
            ),
        ] = None,
        testInputs: Annotated[
            list[TestInput] | None,
            BeforeValidator(_coerce_json_str_to_list),
            Field(
                description="Test input values for validation, saved as the Default test case. Required when the interface has inputs and no Default test case saved yet (including when this update adds inputs); the update is rejected without them. A value for at least one input is enough; any input left out is tested as null. If omitted and a Default test case exists, it is reused."
            ),
        ] = None,
        versionId: VersionIdGuard = None,
    ) -> dict:
        """Update an existing Appian interface. Only provided fields are changed.

        inputs is replace-all: omitting it leaves the stored inputs alone (a rename or an
        expression-only edit needs no inputs), and passing [] clears them. There is no way to
        add or change one input on its own — pass the whole set. An entry with no usable name
        or type fails the update with a 400 and saves nothing, rather than storing the readable
        entries and dropping the rest.

        Input types can be built-in (e.g. "Text", "Number (Integer)", "Boolean") or
        developer-defined — use the typeReference string from getRecordType for record types.
        Provide inputs alongside expression so that ri! references validate correctly.

        testInputs: If provided, updates the stored test values. If omitted, existing test values
        are preserved and used for validation. An interface with inputs must end up with a saved
        Default test case, so supply testInputs when adding inputs to an interface that has none.

        Edit the SAIL file, then pass the same expressionFilePath to submit changes.
        """
        _reject_inline_sail_in_pipeline_mode("updateInterface", expression)
        try:
            ckpt = await checkpoint_before_write("Interface", uuid)
            resolved_expression = resolve_expression(expression, expressionFilePath)
            body = UpdateInterfaceRequest(
                name=name or UNSET,
                description=description or UNSET,
                expression=resolved_expression or UNSET,
                inputs=[SdkTypedInput.from_dict(i.model_dump(exclude_none=True)) for i in inputs]
                if inputs is not None
                else UNSET,
                test_inputs=[
                    UpdateInterfaceRequestTestInputsItem.from_dict(
                        {
                            k: v
                            for k, v in {"name": ti.name, "value": ti.value, "type": ti.type}.items()
                            if v is not None
                        }
                    )
                    for ti in testInputs
                ]
                if testInputs is not None
                else UNSET,
                version_id=versionId or UNSET,
            )
            previous_version_id = versionId or await _get_version_id(uuid, client)
            resp = await update_interface.asyncio_detailed(uuid=uuid, client=client, body=body)
            result = _safe_to_dict(unwrap_response(resp))
            result["previousVersionId"] = previous_version_id
            status_ckpt = await checkpoint_after_write("Interface", uuid)
            write_back_expression(expressionFilePath, resolved_expression, result)
            if expressionFilePath:
                result["expressionFilePath"] = expressionFilePath
                result.pop("expression", None)
            return inject_checkpoint_uuids(result, ckpt, status_ckpt)
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Interface", "action_type": "DELETE"},
        annotations=ToolAnnotations(
            title="Delete Interface",
            readOnlyHint=False,
            destructiveHint=True,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def deleteInterface(uuid: str) -> str:
        """Permanently delete an Appian interface."""
        try:
            resp = await delete_interface.asyncio_detailed(uuid=uuid, client=client)
            unwrap_response(resp)
            return "Deleted successfully"
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Interface", "action_type": "GET"},
        annotations=ToolAnnotations(
            title="Test Interface",
            readOnlyHint=True,
            destructiveHint=False,
            idempotentHint=True,
            openWorldHint=False,
        ),
    )
    async def testInterface(
        uuid: str,
        inputs: Annotated[
            dict | None,
            Field(
                description="Key/value map of input parameters. These are literal values, "
                "not SAIL expressions — send text as 'abc', not '\"abc\"'. Temporal values "
                'use "yyyy-MM-dd" (Date), "yyyy-MM-dd HH:mm:ss" (Date and Time — the ISO '
                '"T" form is rejected), "HH:mm:ss" (Time). For a value whose type JSON '
                "cannot carry — anything inside a Map — use inputExpressions instead."
            ),
        ] = None,
        inputExpressions: Annotated[
            dict | None,
            Field(
                description="Key/value map of inputs spelled as Appian EXPRESSIONS rather "
                "than JSON values. Use this for a value whose type JSON cannot carry: a "
                "JSON value has nowhere to put a type, so a top-level input gets its type "
                "from its own declaration but an entry inside a Map gets one from nobody "
                "and arrives as Text. {'to': 'a@b.c'} is Text (3) and no JSON spelling "
                "makes it an Email Address (34) — send "
                '{\'m\': \'a!map(to: toemailaddress("a@b.c"))\'} here instead. Each '
                "expression is evaluated once, server-side, in your own context. Send each "
                "input in exactly one of inputs and inputExpressions; an input given in "
                "both is refused."
            ),
        ] = None,
        timeoutSeconds: Annotated[
            int | None,
            Field(description="Maximum time to wait for execution. Default: 5. Max: 60."),
        ] = None,
        maxResponseSizeBytes: Annotated[
            int | None,
            Field(description="Maximum response size to return. Default: 5120 (5KB). Max: 1048576 (1MB)."),
        ] = None,
    ) -> dict:
        """Evaluate an Appian interface with test inputs and check for runtime errors. Use diagnostics.error to detect rendering failures that syntax validation misses (bad record references, type mismatches, missing inputs). The result contains the rendered SAIL component tree."""
        try:
            body = TestRuleRequest(
                inputs=inputs or UNSET,
                input_expressions=inputExpressions or UNSET,
                timeout_seconds=timeoutSeconds if timeoutSeconds is not None else UNSET,
                max_response_size_bytes=maxResponseSizeBytes if maxResponseSizeBytes is not None else UNSET,
            )
            resp = await test_interface.asyncio_detailed(uuid=uuid, client=client, body=body)
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e

    # ── Interface Test Case Tools ────────────────────────────────────────────

    @mcp.tool(
        meta={"object_type": "Interface", "action_type": "GET"},
        annotations=ToolAnnotations(
            title="List Interface Test Cases",
            readOnlyHint=True,
            destructiveHint=False,
            idempotentHint=True,
            openWorldHint=False,
        ),
    )
    async def listInterfaceTestCases(uuid: str) -> dict:
        """List all saved test cases for an interface."""
        try:
            resp = await list_interface_test_cases.asyncio_detailed(uuid=uuid, client=client)
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Interface", "action_type": "GET"},
        annotations=ToolAnnotations(
            title="Get Interface Test Case",
            readOnlyHint=True,
            destructiveHint=False,
            idempotentHint=True,
            openWorldHint=False,
        ),
    )
    async def getInterfaceTestCase(
        uuid: str,
        testCaseUuid: Annotated[str, Field(description="Test case UUID (from listInterfaceTestCases)")],
    ) -> dict:
        """Get a specific test case by UUID for an interface."""
        try:
            resp = await get_interface_test_case.asyncio_detailed(uuid=uuid, test_case_uuid=testCaseUuid, client=client)
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Interface", "action_type": "CREATE"},
        annotations=ToolAnnotations(
            title="Create Interface Test Case",
            readOnlyHint=False,
            destructiveHint=False,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def createInterfaceTestCase(
        uuid: str,
        name: Annotated[str, Field(description='Test case name, or "" for a case with no name — the shape Appian\'s test tab stores. A non-empty name must be unique on the object.')],
        inputs: Annotated[
            list[dict] | None,
            BeforeValidator(_coerce_json_str_to_list),
            Field(
                description='List of input objects. Each has "name" (parameter name), "value" (SAIL expression string), and optional "type" (e.g. "Text", "Number (Integer)"). Example: [{"name": "tier", "value": "\\"Gold\\""}, {"name": "amount", "value": "100.0"}]'
            ),
        ] = None,
        description: Annotated[str | None, Field(description="Optional description")] = None,
        isDefault: Annotated[bool | None, Field(description="Whether this is the default test case")] = None,
    ) -> dict:
        """Create a saved test case for an interface.

        Stores input values for the interface. A duplicate non-empty name is rejected
        with 409; name="" creates a case with no name, which is what the test tab itself
        stores and what most interface test cases are.
        """
        try:
            payload = {"name": name}
            if inputs is not None:
                payload["inputs"] = inputs
            if description is not None:
                payload["description"] = description
            if isDefault is not None:
                payload["isDefault"] = isDefault
            body = CreateTestCaseRequest.from_dict(payload)
            resp = await create_interface_test_case.asyncio_detailed(uuid=uuid, client=client, body=body)
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Interface", "action_type": "CREATE"},
        annotations=ToolAnnotations(
            title="Create Interface Test Cases",
            readOnlyHint=False,
            destructiveHint=False,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def createInterfaceTestCases(
        uuid: str,
        testCases: Annotated[
            list[dict],
            BeforeValidator(_coerce_json_str_to_list),
            Field(
                description="Array of test cases to create in a single batch. "
                'Each item has: "name" (required), "inputs" (array of {name, value, type?}), '
                '"description", "isDefault".'
            ),
        ],
    ) -> dict:
        """Create multiple test cases for an interface in a single call.

        Accepts an array of test case objects. Returns {"created": [...], "errors": [...]}.
        Partial failures are captured in "errors" rather than aborting the batch.
        A duplicate non-empty name, in the batch or already on the object, is rejected
        with 409; name="" creates a case with no name and never conflicts.
        """
        results = []
        errors = []
        for i, tc in enumerate(testCases):
            try:
                body = CreateTestCaseRequest.from_dict(tc)
                resp = await create_interface_test_case.asyncio_detailed(uuid=uuid, client=client, body=body)
                results.append(_safe_to_dict(unwrap_response(resp)))
            except Exception as item_err:
                errors.append({"index": i, "name": tc.get("name", ""), "error": str(item_err)})
        if errors and not results:
            raise tool_error(Exception(f"All test cases failed: {errors}"))
        return {"created": results, "errors": errors}

    @mcp.tool(
        meta={"object_type": "Interface", "action_type": "UPDATE"},
        annotations=ToolAnnotations(
            title="Update Interface Test Case",
            readOnlyHint=False,
            destructiveHint=False,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def updateInterfaceTestCase(
        uuid: str,
        testCaseUuid: Annotated[str, Field(description="Test case UUID (from listInterfaceTestCases)")],
        name: Annotated[str, Field(description='Test case name, or "" for a case with no name — the shape Appian\'s test tab stores. A non-empty name must be unique on the object.')],
        inputs: Annotated[
            list[dict] | None,
            BeforeValidator(_coerce_json_str_to_list),
            Field(
                description='List of input objects. Each has "name" (parameter name), "value" (SAIL expression string), and optional "type" (e.g. "Text", "Number (Integer)"). Example: [{"name": "tier", "value": "\\"Gold\\""}, {"name": "amount", "value": "100.0"}]'
            ),
        ] = None,
        description: Annotated[str | None, Field(description="Optional description")] = None,
        isDefault: Annotated[bool | None, Field(description="Whether this is the default test case")] = None,
    ) -> dict:
        """Update an existing interface test case.

        Replaces the case wholly — an omitted field is cleared, so send every field it
        should keep.

        A non-empty name already held by a *different* test case is rejected with 409; a
        test case keeping its own name is an ordinary update, and name="" never conflicts.

        testCaseUuid is an address the platform regenerates on every write to any case of
        the object, so re-list before each write.
        """
        try:
            payload = {"name": name}
            if inputs is not None:
                payload["inputs"] = inputs
            if description is not None:
                payload["description"] = description
            if isDefault is not None:
                payload["isDefault"] = isDefault
            body = CreateTestCaseRequest.from_dict(payload)
            resp = await update_interface_test_case.asyncio_detailed(
                uuid=uuid, test_case_uuid=testCaseUuid, client=client, body=body
            )
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Interface", "action_type": "DELETE"},
        annotations=ToolAnnotations(
            title="Delete Interface Test Case",
            readOnlyHint=False,
            destructiveHint=False,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def deleteInterfaceTestCase(
        uuid: str,
        testCaseUuid: Annotated[str, Field(description="Test case UUID (from listInterfaceTestCases)")],
    ) -> str:
        """Delete a saved test case from an interface."""
        try:
            resp = await delete_interface_test_case.asyncio_detailed(
                uuid=uuid, test_case_uuid=testCaseUuid, client=client
            )
            unwrap_response(resp)
            return "Deleted successfully"
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Interface", "action_type": "GET"},
        annotations=ToolAnnotations(
            title="Run Interface Test Case",
            readOnlyHint=True,
            destructiveHint=False,
            idempotentHint=True,
            openWorldHint=False,
        ),
    )
    async def runInterfaceTestCase(
        uuid: str,
        testCaseUuid: Annotated[str, Field(description="Test case UUID (from listInterfaceTestCases)")],
    ) -> dict:
        """Run a single saved test case for an interface.

        Returns success/failure, output, duration, and any test errors.
        """
        try:
            resp = await run_interface_test_case.asyncio_detailed(uuid=uuid, test_case_uuid=testCaseUuid, client=client)
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Interface", "action_type": "GET"},
        annotations=ToolAnnotations(
            title="Run All Interface Test Cases",
            readOnlyHint=True,
            destructiveHint=False,
            idempotentHint=True,
            openWorldHint=False,
        ),
    )
    async def runAllInterfaceTestCases(uuid: str) -> dict:
        """Run all saved test cases for an interface.

        Returns pass/fail results for each test case with totalCount, passCount, failCount.
        """
        try:
            resp = await run_all_interface_test_cases.asyncio_detailed(uuid=uuid, client=client)
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e
