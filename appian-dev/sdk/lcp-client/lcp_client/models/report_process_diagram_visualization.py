from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="ReportProcessDiagramVisualization")


@_attrs_define
class ReportProcessDiagramVisualization:
    """Process diagram visualization. Renders the discovered process model for the Business Process backing the report.
    Only valid on PROCESS reports. Has no groupings, measures, or display options.

        Attributes:
            type_ (str):
    """

    type_: str

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "type": type_,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_ = d.pop("type")

        report_process_diagram_visualization = cls(
            type_=type_,
        )

        return report_process_diagram_visualization
