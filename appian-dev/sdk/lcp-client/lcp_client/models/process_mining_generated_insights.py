from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.process_mining_insight import ProcessMiningInsight


T = TypeVar("T", bound="ProcessMiningGeneratedInsights")


@_attrs_define
class ProcessMiningGeneratedInsights:
    """
    Attributes:
        metric (float): Baseline KPI value aggregated across all cases
        count (int): Total number of data points (e.g. cases) in the baseline
        insights (list[ProcessMiningInsight]):
    """

    metric: float
    count: int
    insights: list[ProcessMiningInsight]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        metric = self.metric

        count = self.count

        insights = []
        for insights_item_data in self.insights:
            insights_item = insights_item_data.to_dict()
            insights.append(insights_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "metric": metric,
                "count": count,
                "insights": insights,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.process_mining_insight import ProcessMiningInsight  # noqa: PLC0415

        d = dict(src_dict)
        metric = d.pop("metric")

        count = d.pop("count")

        insights = []
        _insights = d.pop("insights")
        for insights_item_data in _insights:
            insights_item = ProcessMiningInsight.from_dict(insights_item_data)

            insights.append(insights_item)

        process_mining_generated_insights = cls(
            metric=metric,
            count=count,
            insights=insights,
        )

        process_mining_generated_insights.additional_properties = d
        return process_mining_generated_insights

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
