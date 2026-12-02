"""Validation domain MCP tools — validateDesignObjects + validateExpression."""

from typing import Annotated

from composer_logging import get_logger
from fastmcp.exceptions import ToolError
from lcp_api_plugin_client.api.quality import validate_design_objects
from lcp_api_plugin_client.api.validation import validate_expression
from lcp_api_plugin_client.models.validate_design_objects_severity import (
    ValidateDesignObjectsSeverity,
)
from lcp_api_plugin_client.models.validate_expression_binding import (
    ValidateExpressionBinding as SdkValidateExpressionBinding,
)
from lcp_api_plugin_client.models.validate_expression_request import (
    ValidateExpressionRequest,
)
from lcp_api_plugin_client.types import UNSET
from mcp.types import ToolAnnotations
from pydantic import Field

from . import _safe_to_dict, tool_error, unwrap_response

LOG = get_logger(__name__)


# Keys the plugin accepts on each binding (LCP-51238, linked mockup navigation).
_BINDING_KEYS = ("name", "domain", "type")


def register_tools(mcp, client, plugin_client=None):
    # plugin_client defaults to client — they're the same for plugin-path tools
    if plugin_client is None:
        plugin_client = client

    @mcp.tool(
        annotations=ToolAnnotations(
            title="Validate Design Objects",
            readOnlyHint=False,
            destructiveHint=False,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def validateDesignObjects(
        objectUuid: Annotated[
            str | None,
            Field(description="UUID of a single object to validate."),
        ] = None,
        appUuid: Annotated[
            str | None,
            Field(description="UUID of the application. Validates all objects in the app."),
        ] = None,
        packageUuid: Annotated[
            str | None,
            Field(description="UUID of the package. Validates all objects in the package."),
        ] = None,
        objectTypes: Annotated[
            str | None,
            Field(
                description=(
                    "Comma-separated object types to validate. "
                    "Valid: EXPRESSION_RULE, INTERFACE, PROCESS_MODEL, RECORD_TYPE, CONSTANT, SITE, "
                    "CONNECTED_SYSTEM, INTEGRATION. Omit to validate all supported types."
                ),
            ),
        ] = None,
        severity: Annotated[
            str | None,
            Field(description="Filter lint findings by severity: HIGH or MEDIUM. Omit to return all."),
        ] = None,
        includeDismissed: Annotated[
            bool | None,
            Field(description="Whether to include dismissed design guidance findings. Defaults to false."),
        ] = None,
        verbose: Annotated[
            bool | None,
            Field(
                description=(
                    "When true, lint findings include the list of affected object UUIDs per finding key. "
                    "Default false — lint returns only counts per key. Since each app/package call "
                    "scans one page of 50 objects, verbose lists UUIDs for that page; use findingKey "
                    "to get every affected object for one key across the whole app or package."
                ),
            ),
        ] = None,
        findingKey: Annotated[
            str | None,
            Field(
                description=(
                    "Return the full list of affected objects for one specific lint finding key "
                    "(e.g. 'object-prefix-mismatch', 'missing-description'). "
                    "Ignores the verbose parameter and the 25-object cap — listing every affected "
                    "object for a single key is not a risk. Only runs lint, skips check and test. "
                    "Applies to app and package scans only; ignored when objectUuid is set."
                ),
            ),
        ] = None,
        startIndex: Annotated[
            int | None,
            Field(
                description=(
                    "Pagination cursor for app and package scans. Objects are scanned in a stable order "
                    "ascending and scanned in pages of 50. Pass 0 (or omit) for the first page; "
                    "then pass the 'nextStartIndex' from the previous response to get the next page. "
                    "When the response has 'isLastBatch': true there are no more pages. Because the "
                    "sort is stable, re-requesting the same startIndex after fixing issues re-scans "
                    "the same objects — use that to confirm a batch is clean before moving on. "
                    "Ignored when objectUuid is set."
                ),
            ),
        ] = None,
    ) -> dict:
        """Validate design objects at three levels: check, test, and lint.

        **check**: Validates every expression field. For process models, also runs
        structural diagnostics. Reports errors and warnings.

        **test**: Runs expression rule test cases and interface test cases. Reports
        failures.

        **lint**: Reports design guidance (recommendations + security warnings from
        Appian's database) and static quality checks (descriptions, naming, security
        config, test coverage, etc.).

        All three levels run by default. Provide objectUuid for a single object,
        appUuid for all objects in an app, packageUuid for all objects in a package.
        Providing findingKey runs only lint (check and test are skipped) and returns the
        objects affected by that one key. findingKey applies to app and package scans
        only; for a single object it is ignored (all three levels run, since one object's
        full findings are already small). findingKey walks every page of the app or package
        in a single call, so on a very large app it can be slow and may time out — if that
        happens, use a paged scan (startIndex) with verbose instead and collect the key's
        objects across pages yourself.

        **Pagination.** App and package scans are paginated: objects are scanned in a stable
        server-side order in pages of 50. The response carries a 'batch' block with
        startIndex, pageSize, totalObjects, and either nextStartIndex (pass it back to get
        the next page) or isLastBatch: true. Pass startIndex to pick a page; omit it for
        the first.

        For an app or package larger than 50 objects, do NOT hold every page in memory and
        merge them yourself — that wastes context and risks miscounting. Instead, after each
        batch call, write its findings to a file on disk and move to the next page, then merge
        the per-batch files at the end, so the full result lives on disk rather than in the
        conversation. Re-run a page after fixing its objects to confirm it is clean before
        advancing — the stable order makes a page reproducible.

        A single page runs check and test for every object on it, so a page of slow objects
        (large process models, long test suites) can itself be slow and, in the worst case, time
        out. A smaller object set — a narrower objectTypes filter — keeps a page responsive.

        verbose includes affected UUIDs per lint key for the current page (≤50 objects).
        """
        try:
            if not objectUuid and not appUuid and not packageUuid:
                raise ToolError("At least one of objectUuid, appUuid, or packageUuid is required")
            if severity and severity.upper() not in ("HIGH", "MEDIUM"):
                raise ToolError(f"Invalid severity '{severity}'; expected HIGH or MEDIUM")

            # DMPD-328: the plugin orchestrates check + test + lint and returns the final shaped
            # response. This tool is a thin pass-through over the generated SDK client — all the
            # aggregation/shaping that used to live here now lives in QualityHandler (Java).
            sev = ValidateDesignObjectsSeverity(severity.upper()) if severity else UNSET
            resp = await validate_design_objects.asyncio_detailed(
                client=plugin_client,
                object_uuid=objectUuid or UNSET,
                app_uuid=appUuid or UNSET,
                package_uuid=packageUuid or UNSET,
                object_types=objectTypes or UNSET,
                severity=sev,
                include_dismissed=includeDismissed if includeDismissed is not None else UNSET,
                verbose=verbose if verbose is not None else UNSET,
                finding_key=findingKey or UNSET,
                start_index=startIndex if startIndex is not None else UNSET,
            )
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            if isinstance(e, ToolError):
                raise
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Validation", "action_type": "GET"},
        annotations=ToolAnnotations(
            title="Validate Expression",
            readOnlyHint=True,
            destructiveHint=False,
            idempotentHint=True,
            openWorldHint=False,
        ),
    )
    async def validateExpression(
        expression: str,
        bindings: list[dict] | None = None,
        isInterface: bool = False,
    ) -> dict:
        """Validate a raw SAIL expression without saving it.

        Runs parse, discovery, and eval passes. No rule inputs or record
        references are stubbed — use for standalone expressions like freeform mockups.

        An expression diagnostic is always ERROR severity, so hasWarnings is
        always False here and warnings is always empty; the warning severity only
        arises for design objects (see validateDesignObjects).

        Args:
            expression: The SAIL expression to validate.
            bindings: Optional variable bindings available to the expression.
            isInterface: Set True when validating an interface/form expression (a SAIL
                component tree, e.g. one using a!formLayout or referencing
                env!features). This routes through the strict interface eval path
                that supplies the client-state context. Leave False for ordinary
                expressions; passing an interface expression with False fails with
                "Could not find variable 'env!features'".
        """
        try:
            body = ValidateExpressionRequest(expression=expression)
            # bindings and isInterface are now declared properties on the request schema
            # (ValidateExpressionRequest), so set the typed fields directly rather than the
            # removed additional_properties escape hatch (the schema is additionalProperties: false).
            if bindings:
                body.bindings = [
                    SdkValidateExpressionBinding.from_dict({k: b[k] for k in _BINDING_KEYS if k in b}) for b in bindings
                ]
            if isInterface:
                body.is_interface = True
            resp = await validate_expression.asyncio_detailed(body=body, client=client)
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e
