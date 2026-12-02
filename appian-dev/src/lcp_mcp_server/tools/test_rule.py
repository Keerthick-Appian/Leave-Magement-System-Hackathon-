"""Unified testRule MCP tool for testing rule-type design objects."""

from typing import Annotated, Literal

from lcp_api_plugin_client.api.expression_rules import test_expression_rule
from lcp_api_plugin_client.api.integrations import test_integration
from lcp_api_plugin_client.models.test_rule_request import TestRuleRequest
from lcp_api_plugin_client.types import UNSET
from pydantic import Field

from . import _safe_to_dict, tool_error, unwrap_response
from mcp.types import ToolAnnotations


def register_tools(mcp, client):
    register(mcp, client)


def register(mcp, client):
    @mcp.tool(
        meta={"object_type": "Test Rule", "action_type": "GET"},
        annotations=ToolAnnotations(
            title="Test Rule",
            readOnlyHint=True,
            destructiveHint=False,
            idempotentHint=True,
            openWorldHint=False,
        ),
    )
    async def testRule(
        uuid: str,
        type: Annotated[
            Literal["EXPRESSION_RULE", "INTEGRATION"],
            Field(description="Object type: EXPRESSION_RULE or INTEGRATION."),
        ],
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
        """Execute an Appian rule with test inputs and return the result. Works for expression rules and integrations — all rule-type objects in Appian. Pass the object's UUID, type, and an optional inputs map."""
        try:
            body = TestRuleRequest(
                inputs=inputs or UNSET,
                input_expressions=inputExpressions or UNSET,
                timeout_seconds=timeoutSeconds if timeoutSeconds is not None else UNSET,
                max_response_size_bytes=maxResponseSizeBytes if maxResponseSizeBytes is not None else UNSET,
            )
            if type == "EXPRESSION_RULE":
                resp = await test_expression_rule.asyncio_detailed(uuid=uuid, client=client, body=body)
            else:
                resp = await test_integration.asyncio_detailed(uuid=uuid, client=client, body=body)
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e
