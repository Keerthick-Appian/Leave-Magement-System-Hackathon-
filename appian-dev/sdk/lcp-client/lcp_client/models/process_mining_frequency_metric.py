from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.process_mining_frequency_metric_count_type import ProcessMiningFrequencyMetricCountType
from ..types import UNSET, Unset

T = TypeVar("T", bound="ProcessMiningFrequencyMetric")


@_attrs_define
class ProcessMiningFrequencyMetric:
    """
    Attributes:
        type_ (str):
        count_type (ProcessMiningFrequencyMetricCountType | Unset):
    """

    type_: str
    count_type: ProcessMiningFrequencyMetricCountType | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_

        count_type: str | Unset = UNSET
        if not isinstance(self.count_type, Unset):
            count_type = self.count_type.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
            }
        )
        if count_type is not UNSET:
            field_dict["countType"] = count_type

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_ = d.pop("type")

        _count_type = d.pop("countType", UNSET)
        count_type: ProcessMiningFrequencyMetricCountType | Unset
        if isinstance(_count_type, Unset):
            count_type = UNSET
        else:
            count_type = ProcessMiningFrequencyMetricCountType(_count_type)

        process_mining_frequency_metric = cls(
            type_=type_,
            count_type=count_type,
        )

        process_mining_frequency_metric.additional_properties = d
        return process_mining_frequency_metric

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
