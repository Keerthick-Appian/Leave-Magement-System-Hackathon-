from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdateTempoReportRequest")


@_attrs_define
class UpdateTempoReportRequest:
    """Request body for updating a tempo report. Every field is optional and an omitted field keeps its current value.
    isTaskReport is refused: a report's kind is fixed at creation. A field not listed here is refused with a 400, not
    ignored, so a body read from a GET cannot be sent back unchanged: send only the fields to change.

        Attributes:
            name (str | Unset): Display name of the report. Omit to keep the current name; it cannot be cleared, because the
                stored column is not nullable. Example: Expense Summary.
            description (str | Unset): Description of the report. Omit to keep the current description; pass "" to clear it.
                Example: Spend by category, current quarter to date.
            url_stub (str | Unset): URL stub for the report. Unique across the environment; a stub already used by another
                report is refused. Omit to keep the current stub — report URLs are user-visible and may be bookmarked. Example:
                expense-summary.
            ui_expr (str | Unset): An Appian SAIL expression. Validated on create/update via two-pass validation (parse +
                eval). Invalid expressions are rejected with HTTP 400.
            version_id (str | Unset): Optimistic concurrency token from a GET. When present, the update is refused with a
                409 if the report changed since it was read. Omit to overwrite unconditionally. Example:
                4f81c2ab-97d5-4e6a-b0d1-2c7e5a91f3b8.
    """

    name: str | Unset = UNSET
    description: str | Unset = UNSET
    url_stub: str | Unset = UNSET
    ui_expr: str | Unset = UNSET
    version_id: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        description = self.description

        url_stub = self.url_stub

        ui_expr = self.ui_expr

        version_id = self.version_id

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description
        if url_stub is not UNSET:
            field_dict["urlStub"] = url_stub
        if ui_expr is not UNSET:
            field_dict["uiExpr"] = ui_expr
        if version_id is not UNSET:
            field_dict["versionId"] = version_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name", UNSET)

        description = d.pop("description", UNSET)

        url_stub = d.pop("urlStub", UNSET)

        ui_expr = d.pop("uiExpr", UNSET)

        version_id = d.pop("versionId", UNSET)

        update_tempo_report_request = cls(
            name=name,
            description=description,
            url_stub=url_stub,
            ui_expr=ui_expr,
            version_id=version_id,
        )

        return update_tempo_report_request
