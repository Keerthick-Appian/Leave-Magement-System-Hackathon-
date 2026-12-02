from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateTaskReportRequest")


@_attrs_define
class CreateTaskReportRequest:
    """Request body for creating a task report. A field not listed here is refused with a 400, not ignored.

    Attributes:
        name (str): Display name of the report Example: Expense Summary.
        ui_expr (str): A single interface rule reference, e.g. `rule!ACME_expenseSummaryReport()`. A task report points
            at one interface and nothing else, and that interface cannot take rule inputs, so this must be a lone `rule!`
            reference with an empty (or absent) argument list — optionally prefixed with `=`. An arbitrary expression is
            refused with a 400: although the stored column holds a free-form expression, one would create a report the
            Appian Designer cannot open. The referenced interface is also validated — a reference that does not evaluate is
            refused rather than stored. Example: rule!ACME_expenseSummaryReport().
        description (str | Unset): Description of the report Example: Spend by category for the current quarter.
        url_stub (str | Unset): URL stub for the report. Unique across the environment; a stub already used by another
            report is refused. Generated when omitted — the stored column is not nullable, so a report always has one.
            Example: expense-summary.
        app_uuid (str | Unset): Application to add the report to. Also gives it that application's security, using a
            report's own roles (administrator through viewer) rather than content roles. Omitted, the report is visible only
            to its creator. Example: _a-0000f020-147f-8000-9bc8-011c48011c48_18187.
    """

    name: str
    ui_expr: str
    description: str | Unset = UNSET
    url_stub: str | Unset = UNSET
    app_uuid: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        ui_expr = self.ui_expr

        description = self.description

        url_stub = self.url_stub

        app_uuid = self.app_uuid

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
                "uiExpr": ui_expr,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if url_stub is not UNSET:
            field_dict["urlStub"] = url_stub
        if app_uuid is not UNSET:
            field_dict["appUuid"] = app_uuid

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        ui_expr = d.pop("uiExpr")

        description = d.pop("description", UNSET)

        url_stub = d.pop("urlStub", UNSET)

        app_uuid = d.pop("appUuid", UNSET)

        create_task_report_request = cls(
            name=name,
            ui_expr=ui_expr,
            description=description,
            url_stub=url_stub,
            app_uuid=app_uuid,
        )

        return create_task_report_request
