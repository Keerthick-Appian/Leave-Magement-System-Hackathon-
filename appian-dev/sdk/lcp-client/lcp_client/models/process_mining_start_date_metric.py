from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.process_mining_start_date_metric_aggregation_function import (
    ProcessMiningStartDateMetricAggregationFunction,
)

T = TypeVar("T", bound="ProcessMiningStartDateMetric")


@_attrs_define
class ProcessMiningStartDateMetric:
    """
    Attributes:
        type_ (str):
        aggregation_function (ProcessMiningStartDateMetricAggregationFunction):
    """

    type_: str
    aggregation_function: ProcessMiningStartDateMetricAggregationFunction
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_

        aggregation_function = self.aggregation_function.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
                "aggregationFunction": aggregation_function,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_ = d.pop("type")

        aggregation_function = ProcessMiningStartDateMetricAggregationFunction(d.pop("aggregationFunction"))

        process_mining_start_date_metric = cls(
            type_=type_,
            aggregation_function=aggregation_function,
        )

        process_mining_start_date_metric.additional_properties = d
        return process_mining_start_date_metric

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
