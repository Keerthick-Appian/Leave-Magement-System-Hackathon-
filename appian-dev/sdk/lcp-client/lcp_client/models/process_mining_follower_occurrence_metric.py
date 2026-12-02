from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.process_mining_follower_occurrence_metric_count_format import (
    ProcessMiningFollowerOccurrenceMetricCountFormat,
)
from ..models.process_mining_follower_occurrence_metric_level import ProcessMiningFollowerOccurrenceMetricLevel
from ..types import UNSET, Unset

T = TypeVar("T", bound="ProcessMiningFollowerOccurrenceMetric")


@_attrs_define
class ProcessMiningFollowerOccurrenceMetric:
    """
    Attributes:
        type_ (str):
        from_activity (str):
        to_activity (str):
        min_duration_ms (int):
        max_duration_ms (int):
        level (ProcessMiningFollowerOccurrenceMetricLevel):
        count_format (ProcessMiningFollowerOccurrenceMetricCountFormat):
        direct (bool | Unset):  Default: False.
        inverted (bool | Unset):  Default: False.
    """

    type_: str
    from_activity: str
    to_activity: str
    min_duration_ms: int
    max_duration_ms: int
    level: ProcessMiningFollowerOccurrenceMetricLevel
    count_format: ProcessMiningFollowerOccurrenceMetricCountFormat
    direct: bool | Unset = False
    inverted: bool | Unset = False
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_

        from_activity = self.from_activity

        to_activity = self.to_activity

        min_duration_ms = self.min_duration_ms

        max_duration_ms = self.max_duration_ms

        level = self.level.value

        count_format = self.count_format.value

        direct = self.direct

        inverted = self.inverted

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
                "fromActivity": from_activity,
                "toActivity": to_activity,
                "minDurationMs": min_duration_ms,
                "maxDurationMs": max_duration_ms,
                "level": level,
                "countFormat": count_format,
            }
        )
        if direct is not UNSET:
            field_dict["direct"] = direct
        if inverted is not UNSET:
            field_dict["inverted"] = inverted

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_ = d.pop("type")

        from_activity = d.pop("fromActivity")

        to_activity = d.pop("toActivity")

        min_duration_ms = d.pop("minDurationMs")

        max_duration_ms = d.pop("maxDurationMs")

        level = ProcessMiningFollowerOccurrenceMetricLevel(d.pop("level"))

        count_format = ProcessMiningFollowerOccurrenceMetricCountFormat(d.pop("countFormat"))

        direct = d.pop("direct", UNSET)

        inverted = d.pop("inverted", UNSET)

        process_mining_follower_occurrence_metric = cls(
            type_=type_,
            from_activity=from_activity,
            to_activity=to_activity,
            min_duration_ms=min_duration_ms,
            max_duration_ms=max_duration_ms,
            level=level,
            count_format=count_format,
            direct=direct,
            inverted=inverted,
        )

        process_mining_follower_occurrence_metric.additional_properties = d
        return process_mining_follower_occurrence_metric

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
