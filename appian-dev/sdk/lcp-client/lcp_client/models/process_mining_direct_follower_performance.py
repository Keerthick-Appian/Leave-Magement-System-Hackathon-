from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="ProcessMiningDirectFollowerPerformance")


@_attrs_define
class ProcessMiningDirectFollowerPerformance:
    """
    Attributes:
        from_activity (str):
        to_activity (str):
        count (int):
        case_count (int):
        total_duration_ms (int):
        min_duration_ms (int):
        max_duration_ms (int):
        mean_duration_ms (int):
        median_duration_ms (int):
    """

    from_activity: str
    to_activity: str
    count: int
    case_count: int
    total_duration_ms: int
    min_duration_ms: int
    max_duration_ms: int
    mean_duration_ms: int
    median_duration_ms: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from_activity = self.from_activity

        to_activity = self.to_activity

        count = self.count

        case_count = self.case_count

        total_duration_ms = self.total_duration_ms

        min_duration_ms = self.min_duration_ms

        max_duration_ms = self.max_duration_ms

        mean_duration_ms = self.mean_duration_ms

        median_duration_ms = self.median_duration_ms

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "fromActivity": from_activity,
                "toActivity": to_activity,
                "count": count,
                "caseCount": case_count,
                "totalDurationMs": total_duration_ms,
                "minDurationMs": min_duration_ms,
                "maxDurationMs": max_duration_ms,
                "meanDurationMs": mean_duration_ms,
                "medianDurationMs": median_duration_ms,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        from_activity = d.pop("fromActivity")

        to_activity = d.pop("toActivity")

        count = d.pop("count")

        case_count = d.pop("caseCount")

        total_duration_ms = d.pop("totalDurationMs")

        min_duration_ms = d.pop("minDurationMs")

        max_duration_ms = d.pop("maxDurationMs")

        mean_duration_ms = d.pop("meanDurationMs")

        median_duration_ms = d.pop("medianDurationMs")

        process_mining_direct_follower_performance = cls(
            from_activity=from_activity,
            to_activity=to_activity,
            count=count,
            case_count=case_count,
            total_duration_ms=total_duration_ms,
            min_duration_ms=min_duration_ms,
            max_duration_ms=max_duration_ms,
            mean_duration_ms=mean_duration_ms,
            median_duration_ms=median_duration_ms,
        )

        process_mining_direct_follower_performance.additional_properties = d
        return process_mining_direct_follower_performance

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
