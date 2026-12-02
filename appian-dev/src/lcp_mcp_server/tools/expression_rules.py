"""Expression Rules domain MCP tools."""

from typing import Annotated

from lcp_api_plugin_client.api.applications import list_application_expression_rules
from lcp_api_plugin_client.api.expression_rules import (
    create_expression_rule,
    create_expression_rule_test_case,
    delete_expression_rule,
    delete_expression_rule_test_case,
    get_expression_rule_by_uuid,
    get_expression_rule_test_case,
    list_expression_rule_test_cases,
    list_expression_rules,
    run_all_expression_rule_test_cases,
    run_expression_rule_test_case,
    update_expression_rule,
    update_expression_rule_test_case,
)
from lcp_api_plugin_client.models.create_expression_rule_request import (
    CreateExpressionRuleRequest,
)
from lcp_api_plugin_client.models.create_expression_rule_request_test_inputs_item import (
    CreateExpressionRuleRequestTestInputsItem,
)
from lcp_api_plugin_client.models.create_test_case_request import (
    CreateTestCaseRequest,
)
from lcp_api_plugin_client.models.typed_input import TypedInput as SdkTypedInput
from lcp_api_plugin_client.models.update_expression_rule_request import (
    UpdateExpressionRuleRequest,
)
from lcp_api_plugin_client.models.update_expression_rule_request_test_inputs_item import (
    UpdateExpressionRuleRequestTestInputsItem,
)
from fastmcp.exceptions import ToolError
from lcp_api_plugin_client.types import UNSET
from mcp.types import ToolAnnotations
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
from ..tool_checkpoints import checkpoint_before_write, checkpoint_after_write, inject_checkpoint_uuids
from .models import TypedInput, TestInput


async def _get_version_id(uuid: str, client) -> str | None:
    resp = await get_expression_rule_by_uuid.asyncio_detailed(uuid=uuid, client=client)
    return _safe_to_dict(unwrap_response(resp)).get("versionId")


def register_tools(mcp, client):
    @mcp.tool(
        meta={"object_type": "Expression Rule", "action_type": "GET"},
        annotations=ToolAnnotations(
            title="List Expression Rules",
            readOnlyHint=True,
            destructiveHint=False,
            idempotentHint=True,
            openWorldHint=False,
        ),
    )
    async def listExpressionRules(
        appUuid: str,
        query: str | None = None,
        limit: int = 50,
        offset: int = 0,
    ) -> dict:
        """List Appian expression rules with optional filtering. Use appUuid to scope to an application."""
        try:
            if appUuid:
                resp = await list_application_expression_rules.asyncio_detailed(
                    app_uuid=appUuid,
                    client=client,
                    query=query or UNSET,
                    limit=limit,
                    offset=offset,
                )
            else:
                resp = await list_expression_rules.asyncio_detailed(
                    client=client,
                    query=query or UNSET,
                    limit=limit,
                    offset=offset,
                )
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Expression Rule", "action_type": "GET"},
        annotations=ToolAnnotations(
            title="Get Expression Rule",
            readOnlyHint=True,
            destructiveHint=False,
            idempotentHint=True,
            openWorldHint=False,
        ),
    )
    async def getExpressionRule(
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
        """Get a single Appian expression rule by UUID.

        Writes the expression body to expressionFilePath and strips it from the
        response. Edit the file directly, then pass the path to updateExpressionRule.

        Pass `version` (a token from listObjectVersions) to retrieve a past version;
        the result can be re-saved via updateExpressionRule to restore that configuration.
        """
        try:
            resp = await get_expression_rule_by_uuid.asyncio_detailed(
                uuid=uuid, client=client, version=version if version else UNSET
            )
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
        meta={"object_type": "Expression Rule", "action_type": "CREATE"},
        annotations=ToolAnnotations(
            title="Create Expression Rule",
            readOnlyHint=False,
            destructiveHint=False,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def createExpressionRule(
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
                "Write the expression to this file before calling createExpressionRule. "
                "The file content is submitted as the expression."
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
                description="Test input values for validation and as default test values. If not provided, validation uses null inputs. Once saved, these become the default test values used on subsequent updates."
            ),
        ] = None,
    ) -> dict:
        """Create a new Appian expression rule.

        Provide either appUuid (to auto-select the app's Rules and Constants folder) or
        parentFolderUuid (to target a specific folder). If both are given, parentFolderUuid wins.

        Write the SAIL expression to a local file first, then pass its path as
        expressionFilePath. The file content is submitted as the expression.

        Input types can be built-in (e.g. "Text", "Number (Integer)", "Boolean") or
        developer-defined — use the typeReference string from getRecordType for record types.

        Provide testInputs to validate with real values instead of nulls, useful for expressions
        that require non-null inputs. These values are saved as default test values.

        On validation failure, fix the file and call updateExpressionRule with the same path.
        """
        if not appUuid and not parentFolderUuid:
            raise ToolError("Either appUuid or parentFolderUuid must be provided.")
        try:
            resolved_expression = resolve_expression(expression, expressionFilePath)

            body = CreateExpressionRuleRequest(
                name=name,
                app_uuid=appUuid or UNSET,
                parent_folder_uuid=parentFolderUuid or UNSET,
                description=description or UNSET,
                expression=resolved_expression or UNSET,
                inputs=[SdkTypedInput.from_dict(i.model_dump(exclude_none=True)) for i in inputs]
                if inputs is not None
                else UNSET,
                test_inputs=[
                    CreateExpressionRuleRequestTestInputsItem.from_dict(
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
            resp = await create_expression_rule.asyncio_detailed(client=client, body=body)
            result = _safe_to_dict(unwrap_response(resp))
            created_uuid = result.get("uuid")
            status_ckpt = await checkpoint_after_write("Expression Rule", created_uuid) if created_uuid else None
            write_back_expression(expressionFilePath, resolved_expression, result)
            if expressionFilePath:
                result["expressionFilePath"] = expressionFilePath
                result.pop("expression", None)
            return inject_checkpoint_uuids(result, None, status_ckpt)
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Expression Rule", "action_type": "UPDATE"},
        annotations=ToolAnnotations(
            title="Update Expression Rule",
            readOnlyHint=False,
            destructiveHint=False,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def updateExpressionRule(
        uuid: str,
        expressionFilePath: Annotated[
            str | None,
            Field(
                description="Absolute path to the local file containing the SAIL expression. "
                "Edit the file from getExpressionRule or createExpressionRule, then pass the same path here. "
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
                description="Replaces the rule's whole input set. Omit it to leave the existing "
                "inputs unchanged; pass an empty list to remove them all. When you do pass it, "
                "pass the complete set."
            ),
        ] = None,
        testInputs: Annotated[
            list[TestInput] | None,
            BeforeValidator(_coerce_json_str_to_list),
            Field(
                description="Test input values for validation. If not provided, existing test values are reused. If none exist, validation uses null inputs."
            ),
        ] = None,
        versionId: VersionIdGuard = None,
    ) -> dict:
        """Update an existing Appian expression rule. Only provided fields are changed.

        inputs is replace-all: omitting it leaves the stored inputs alone (a rename or an
        expression-only edit needs no inputs), and passing [] clears them. There is no way to
        add or change one input on its own — pass the whole set. An entry with no usable name
        or type fails the update with a 400 and saves nothing, rather than storing the readable
        entries and dropping the rest.

        Input types can be built-in (e.g. "Text", "Number (Integer)", "Boolean") or
        developer-defined — use the typeReference string from getRecordType for record types.

        Edit the SAIL file, then pass the same expressionFilePath to submit changes.

        testInputs: If provided, updates the stored test values. If omitted, existing test values
        are preserved and used for validation.
        """
        try:
            ckpt = await checkpoint_before_write("Expression Rule", uuid)
            resolved_expression = resolve_expression(expression, expressionFilePath)

            body = UpdateExpressionRuleRequest(
                name=name or UNSET,
                description=description or UNSET,
                expression=resolved_expression or UNSET,
                inputs=[SdkTypedInput.from_dict(i.model_dump(exclude_none=True)) for i in inputs]
                if inputs is not None
                else UNSET,
                test_inputs=[
                    UpdateExpressionRuleRequestTestInputsItem.from_dict(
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
            resp = await update_expression_rule.asyncio_detailed(uuid=uuid, client=client, body=body)
            result = _safe_to_dict(unwrap_response(resp))
            result["previousVersionId"] = previous_version_id
            status_ckpt = await checkpoint_after_write("Expression Rule", uuid)
            write_back_expression(expressionFilePath, resolved_expression, result)
            if expressionFilePath:
                result["expressionFilePath"] = expressionFilePath
                result.pop("expression", None)
            return inject_checkpoint_uuids(result, ckpt, status_ckpt)
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Expression Rule", "action_type": "DELETE"},
        annotations=ToolAnnotations(
            title="Delete Expression Rule",
            readOnlyHint=False,
            destructiveHint=True,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def deleteExpressionRule(uuid: str) -> str:
        """Permanently delete an Appian expression rule."""
        try:
            resp = await delete_expression_rule.asyncio_detailed(uuid=uuid, client=client)
            unwrap_response(resp)
            return "Deleted successfully"
        except Exception as e:
            raise tool_error(e) from e

    # ── Expression Rule Test Case Tools ──────────────────────────────────────

    @mcp.tool(
        meta={"object_type": "Expression Rule", "action_type": "GET"},
        annotations=ToolAnnotations(
            title="List Expression Rule Test Cases",
            readOnlyHint=True,
            destructiveHint=False,
            idempotentHint=True,
            openWorldHint=False,
        ),
    )
    async def listExpressionRuleTestCases(uuid: str) -> dict:
        """List all saved test cases for an expression rule."""
        try:
            resp = await list_expression_rule_test_cases.asyncio_detailed(uuid=uuid, client=client)
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Expression Rule", "action_type": "GET"},
        annotations=ToolAnnotations(
            title="Get Expression Rule Test Case",
            readOnlyHint=True,
            destructiveHint=False,
            idempotentHint=True,
            openWorldHint=False,
        ),
    )
    async def getExpressionRuleTestCase(
        uuid: str,
        testCaseUuid: Annotated[str, Field(description="Test case UUID (from listExpressionRuleTestCases)")],
    ) -> dict:
        """Get a specific test case by UUID for an expression rule."""
        try:
            resp = await get_expression_rule_test_case.asyncio_detailed(
                uuid=uuid, test_case_uuid=testCaseUuid, client=client
            )
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Expression Rule", "action_type": "CREATE"},
        annotations=ToolAnnotations(
            title="Create Expression Rule Test Case",
            readOnlyHint=False,
            destructiveHint=False,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def createExpressionRuleTestCase(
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
        assertionType: Annotated[
            str | None,
            Field(description="Assertion mode. Values: NO_ERRORS (default), EXPECTED_OUTPUT, RESULT_ASSERTIONS."),
        ] = None,
        expectedOutput: Annotated[
            str | None,
            Field(
                description="SAIL expression for the expected output: 42, or a text value written with its own quotes. Evaluated with no bindings, so it must be self-contained (no ri! or test!) — one that is not is rejected with 400, not stored. Its evaluated TYPE is asserted as well as its value, so spell the type you want: todecimal(1), not 1, for a rule returning a Decimal. Used when assertionType=EXPECTED_OUTPUT."
            ),
        ] = None,
        expectedOutputType: Annotated[
            str | None,
            Field(
                description='Optional, and only ever "Any Type" (the default when omitted). The expected output is stored as an expression, and Appian only pairs an expression with Any Type; a scalar type ("Text", "Boolean", ...) is rejected with 400 because the designer could not then edit the test case. Spell the type in expectedOutput instead.'
            ),
        ] = None,
        resultAssertion: Annotated[
            str | None,
            Field(
                description="SAIL expression returning true or false, with the rule's output bound as test!output — e.g. \"test!output = 42\". Not `result` or `fv!result`, which are not bindings: the API resolves the expression's references on write, so one of those is rejected with 400 rather than stored. Keep to test!output: the designer also binds rule inputs as ri!<name>, but runExpressionRuleTestCase does not. Used when assertionType=RESULT_ASSERTIONS."
            ),
        ] = None,
    ) -> dict:
        """Create a saved test case for an expression rule.

        Stores inputs for the rule. When run via runExpressionRuleTestCase, the platform
        evaluates the rule with these inputs. A duplicate non-empty name is rejected
        with 409; name="" creates a case with no name and never conflicts.

        An assertion expression is parsed and its references resolved before anything is
        stored: one that does not parse, or that names something the assertion's bindings
        do not provide, is rejected with 400 and no test case is created.
        """
        try:
            payload = {"name": name}
            if inputs is not None:
                payload["inputs"] = inputs
            if description is not None:
                payload["description"] = description
            if isDefault is not None:
                payload["isDefault"] = isDefault
            if assertionType is not None:
                payload["assertionType"] = assertionType
            if expectedOutput is not None:
                payload["expectedOutput"] = expectedOutput
            if expectedOutputType is not None:
                payload["expectedOutputType"] = expectedOutputType
            if resultAssertion is not None:
                payload["resultAssertion"] = resultAssertion
            body = CreateTestCaseRequest.from_dict(payload)
            resp = await create_expression_rule_test_case.asyncio_detailed(uuid=uuid, client=client, body=body)
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Expression Rule", "action_type": "CREATE"},
        annotations=ToolAnnotations(
            title="Create Expression Rule Test Cases",
            readOnlyHint=False,
            destructiveHint=False,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def createExpressionRuleTestCases(
        uuid: str,
        testCases: Annotated[
            list[dict],
            BeforeValidator(_coerce_json_str_to_list),
            Field(
                description="Array of test cases to create in a single batch. "
                'Each item has: "name" (required), "inputs" (array of {name, value, type?}), '
                '"description", "isDefault", "assertionType", "expectedOutput", "expectedOutputType", "resultAssertion". '
                "Input and expectedOutput values are SAIL expressions, not literals — text "
                "needs embedded quotes ('\"text\"')."
            ),
        ],
    ) -> dict:
        """Create multiple test cases for an expression rule in a single call.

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
                resp = await create_expression_rule_test_case.asyncio_detailed(uuid=uuid, client=client, body=body)
                results.append(_safe_to_dict(unwrap_response(resp)))
            except Exception as item_err:
                errors.append({"index": i, "name": tc.get("name", ""), "error": str(item_err)})
        if errors and not results:
            raise tool_error(Exception(f"All test cases failed: {errors}"))
        return {"created": results, "errors": errors}

    @mcp.tool(
        meta={"object_type": "Expression Rule", "action_type": "UPDATE"},
        annotations=ToolAnnotations(
            title="Update Expression Rule Test Case",
            readOnlyHint=False,
            destructiveHint=False,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def updateExpressionRuleTestCase(
        uuid: str,
        testCaseUuid: Annotated[str, Field(description="Test case UUID (from listExpressionRuleTestCases)")],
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
        assertionType: Annotated[
            str | None,
            Field(description="Assertion mode. Values: NO_ERRORS (default), EXPECTED_OUTPUT, RESULT_ASSERTIONS."),
        ] = None,
        expectedOutput: Annotated[
            str | None,
            Field(
                description="SAIL expression for the expected output: 42, or a text value written with its own quotes. Evaluated with no bindings, so it must be self-contained (no ri! or test!) — one that is not is rejected with 400, not stored. Its evaluated TYPE is asserted as well as its value, so spell the type you want: todecimal(1), not 1, for a rule returning a Decimal. Used when assertionType=EXPECTED_OUTPUT."
            ),
        ] = None,
        expectedOutputType: Annotated[
            str | None,
            Field(
                description='Optional, and only ever "Any Type" (the default when omitted). The expected output is stored as an expression, and Appian only pairs an expression with Any Type; a scalar type ("Text", "Boolean", ...) is rejected with 400 because the designer could not then edit the test case. Spell the type in expectedOutput instead.'
            ),
        ] = None,
        resultAssertion: Annotated[
            str | None,
            Field(
                description="SAIL expression returning true or false, with the rule's output bound as test!output — e.g. \"test!output = 42\". Not `result` or `fv!result`, which are not bindings: the API resolves the expression's references on write, so one of those is rejected with 400 rather than stored. Keep to test!output: the designer also binds rule inputs as ri!<name>, but runExpressionRuleTestCase does not. Used when assertionType=RESULT_ASSERTIONS."
            ),
        ] = None,
    ) -> dict:
        """Update an existing expression rule test case.

        Replaces the case wholly — an omitted field is cleared, so send every field it
        should keep.

        A non-empty name already held by a *different* test case is rejected with 409; a
        test case keeping its own name is an ordinary update, and name="" never conflicts.

        testCaseUuid must be current. Every write to an object's test data rewrites the
        whole set and mints a fresh UUID for each case, so a UUID read before an earlier
        create, update or delete no longer resolves and this returns 404. Re-list the
        object's test cases and match on name to get the current UUID.
        """
        try:
            payload = {"name": name}
            if inputs is not None:
                payload["inputs"] = inputs
            if description is not None:
                payload["description"] = description
            if isDefault is not None:
                payload["isDefault"] = isDefault
            if assertionType is not None:
                payload["assertionType"] = assertionType
            if expectedOutput is not None:
                payload["expectedOutput"] = expectedOutput
            if expectedOutputType is not None:
                payload["expectedOutputType"] = expectedOutputType
            if resultAssertion is not None:
                payload["resultAssertion"] = resultAssertion
            body = CreateTestCaseRequest.from_dict(payload)
            resp = await update_expression_rule_test_case.asyncio_detailed(
                uuid=uuid, test_case_uuid=testCaseUuid, client=client, body=body
            )
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Expression Rule", "action_type": "DELETE"},
        annotations=ToolAnnotations(
            title="Delete Expression Rule Test Case",
            readOnlyHint=False,
            destructiveHint=False,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def deleteExpressionRuleTestCase(
        uuid: str,
        testCaseUuid: Annotated[str, Field(description="Test case UUID (from listExpressionRuleTestCases)")],
    ) -> str:
        """Delete a saved test case from an expression rule."""
        try:
            resp = await delete_expression_rule_test_case.asyncio_detailed(
                uuid=uuid, test_case_uuid=testCaseUuid, client=client
            )
            unwrap_response(resp)
            return "Deleted successfully"
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Expression Rule", "action_type": "GET"},
        annotations=ToolAnnotations(
            title="Run Expression Rule Test Case",
            readOnlyHint=True,
            destructiveHint=False,
            idempotentHint=True,
            openWorldHint=False,
        ),
    )
    async def runExpressionRuleTestCase(
        uuid: str,
        testCaseUuid: Annotated[str, Field(description="Test case UUID (from listExpressionRuleTestCases)")],
    ) -> dict:
        """Run a single saved test case for an expression rule.

        Returns success/failure, output, duration, and any test errors.
        """
        try:
            resp = await run_expression_rule_test_case.asyncio_detailed(
                uuid=uuid, test_case_uuid=testCaseUuid, client=client
            )
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Expression Rule", "action_type": "GET"},
        annotations=ToolAnnotations(
            title="Run All Expression Rule Test Cases",
            readOnlyHint=True,
            destructiveHint=False,
            idempotentHint=True,
            openWorldHint=False,
        ),
    )
    async def runAllExpressionRuleTestCases(uuid: str) -> dict:
        """Run all saved test cases for an expression rule.

        Returns pass/fail results for each test case with totalCount, passCount, failCount.
        """
        try:
            resp = await run_all_expression_rule_test_cases.asyncio_detailed(uuid=uuid, client=client)
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e
