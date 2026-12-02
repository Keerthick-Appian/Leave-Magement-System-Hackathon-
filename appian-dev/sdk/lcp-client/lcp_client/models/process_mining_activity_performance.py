from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ProcessMiningActivityPerformance")


@_attrs_define
class ProcessMiningActivityPerformance:
    """
    Attributes:
        count (int | Unset):
        case_count (int | Unset):
        total_duration_ms (int | Unset): Total duration in milliseconds
        min_duration_ms (int | Unset): Min duration in milliseconds
        max_duration_ms (int | Unset): Max duration in milliseconds
        mean_duration_ms (int | Unset): Mean duration in milliseconds
        median_duration_ms (int | Unset): Median duration in milliseconds
    """

    count: int | Unset = UNSET
    case_count: int | Unset = UNSET
    total_duration_ms: int | Unset = UNSET
    min_duration_ms: int | Unset = UNSET
    max_duration_ms: int | Unset = UNSET
    mean_duration_ms: int | Unset = UNSET
    median_duration_ms: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        count = self.count

        case_count = self.case_count

        total_duration_ms = self.total_duration_ms

        min_duration_ms = self.min_duration_ms

        max_duration_ms = self.max_duration_ms

        mean_duration_ms = self.mean_duration_ms

        median_duration_ms = self.median_duration_ms

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if count is not UNSET:
            field_dict["count"] = count
        if case_count is not UNSET:
            field_dict["caseCount"] = case_count
        if total_duration_ms is not UNSET:
            field_dict["totalDurationMs"] = total_duration_ms
        if min_duration_ms is not UNSET:
            field_dict["minDurationMs"] = min_duration_ms
        if max_duration_ms is not UNSET:
            field_dict["maxDurationMs"] = max_duration_ms
        if mean_duration_ms is not UNSET:
            field_dict["meanDurationMs"] = mean_duration_ms
        if median_duration_ms is not UNSET:
            field_dict["medianDurationMs"] = median_duration_ms

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        count = d.pop("count", UNSET)

        case_count = d.pop("caseCount", UNSET)

        total_duration_ms = d.pop("totalDurationMs", UNSET)

        min_duration_ms = d.pop("minDurationMs", UNSET)

        max_duration_ms = d.pop("maxDurationMs", UNSET)

        mean_duration_ms = d.pop("meanDurationMs", UNSET)

        median_duration_ms = d.pop("medianDurationMs", UNSET)

        process_mining_activity_performance = cls(
            count=count,
            case_count=case_count,
            total_duration_ms=total_duration_ms,
            min_duration_ms=min_duration_ms,
            max_duration_ms=max_duration_ms,
            mean_duration_ms=mean_duration_ms,
            median_duration_ms=median_duration_ms,
        )

        process_mining_activity_performance.additional_properties = d
        return process_mining_activity_performance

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
