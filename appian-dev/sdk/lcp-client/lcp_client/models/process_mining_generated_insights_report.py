from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.process_mining_generated_insights_report_status import ProcessMiningGeneratedInsightsReportStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.process_mining_generated_insights import ProcessMiningGeneratedInsights


T = TypeVar("T", bound="ProcessMiningGeneratedInsightsReport")


@_attrs_define
class ProcessMiningGeneratedInsightsReport:
    """
    Attributes:
        kpi_id (UUID):
        status (ProcessMiningGeneratedInsightsReportStatus):
        generated_insights (ProcessMiningGeneratedInsights | Unset):
    """

    kpi_id: UUID
    status: ProcessMiningGeneratedInsightsReportStatus
    generated_insights: ProcessMiningGeneratedInsights | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        kpi_id = str(self.kpi_id)

        status = self.status.value

        generated_insights: dict[str, Any] | Unset = UNSET
        if not isinstance(self.generated_insights, Unset):
            generated_insights = self.generated_insights.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "kpiId": kpi_id,
                "status": status,
            }
        )
        if generated_insights is not UNSET:
            field_dict["generatedInsights"] = generated_insights

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.process_mining_generated_insights import ProcessMiningGeneratedInsights  # noqa: PLC0415

        d = dict(src_dict)
        kpi_id = UUID(d.pop("kpiId"))

        status = ProcessMiningGeneratedInsightsReportStatus(d.pop("status"))

        _generated_insights = d.pop("generatedInsights", UNSET)
        generated_insights: ProcessMiningGeneratedInsights | Unset
        if isinstance(_generated_insights, Unset):
            generated_insights = UNSET
        else:
            generated_insights = ProcessMiningGeneratedInsights.from_dict(_generated_insights)

        process_mining_generated_insights_report = cls(
            kpi_id=kpi_id,
            status=status,
            generated_insights=generated_insights,
        )

        process_mining_generated_insights_report.additional_properties = d
        return process_mining_generated_insights_report

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
