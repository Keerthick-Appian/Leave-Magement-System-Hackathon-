from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ProcessMiningActivityPerformanceExtrema")


@_attrs_define
class ProcessMiningActivityPerformanceExtrema:
    """
    Attributes:
        min_mean_duration_ms (int | Unset):
        max_mean_duration_ms (int | Unset):
        min_median_duration_ms (int | Unset):
        max_median_duration_ms (int | Unset):
        min_total_duration_ms (int | Unset):
        max_total_duration_ms (int | Unset):
        min_count (int | Unset):
        max_count (int | Unset):
        min_case_count (int | Unset):
        max_case_count (int | Unset):
    """

    min_mean_duration_ms: int | Unset = UNSET
    max_mean_duration_ms: int | Unset = UNSET
    min_median_duration_ms: int | Unset = UNSET
    max_median_duration_ms: int | Unset = UNSET
    min_total_duration_ms: int | Unset = UNSET
    max_total_duration_ms: int | Unset = UNSET
    min_count: int | Unset = UNSET
    max_count: int | Unset = UNSET
    min_case_count: int | Unset = UNSET
    max_case_count: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        min_mean_duration_ms = self.min_mean_duration_ms

        max_mean_duration_ms = self.max_mean_duration_ms

        min_median_duration_ms = self.min_median_duration_ms

        max_median_duration_ms = self.max_median_duration_ms

        min_total_duration_ms = self.min_total_duration_ms

        max_total_duration_ms = self.max_total_duration_ms

        min_count = self.min_count

        max_count = self.max_count

        min_case_count = self.min_case_count

        max_case_count = self.max_case_count

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if min_mean_duration_ms is not UNSET:
            field_dict["minMeanDurationMs"] = min_mean_duration_ms
        if max_mean_duration_ms is not UNSET:
            field_dict["maxMeanDurationMs"] = max_mean_duration_ms
        if min_median_duration_ms is not UNSET:
            field_dict["minMedianDurationMs"] = min_median_duration_ms
        if max_median_duration_ms is not UNSET:
            field_dict["maxMedianDurationMs"] = max_median_duration_ms
        if min_total_duration_ms is not UNSET:
            field_dict["minTotalDurationMs"] = min_total_duration_ms
        if max_total_duration_ms is not UNSET:
            field_dict["maxTotalDurationMs"] = max_total_duration_ms
        if min_count is not UNSET:
            field_dict["minCount"] = min_count
        if max_count is not UNSET:
            field_dict["maxCount"] = max_count
        if min_case_count is not UNSET:
            field_dict["minCaseCount"] = min_case_count
        if max_case_count is not UNSET:
            field_dict["maxCaseCount"] = max_case_count

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        min_mean_duration_ms = d.pop("minMeanDurationMs", UNSET)

        max_mean_duration_ms = d.pop("maxMeanDurationMs", UNSET)

        min_median_duration_ms = d.pop("minMedianDurationMs", UNSET)

        max_median_duration_ms = d.pop("maxMedianDurationMs", UNSET)

        min_total_duration_ms = d.pop("minTotalDurationMs", UNSET)

        max_total_duration_ms = d.pop("maxTotalDurationMs", UNSET)

        min_count = d.pop("minCount", UNSET)

        max_count = d.pop("maxCount", UNSET)

        min_case_count = d.pop("minCaseCount", UNSET)

        max_case_count = d.pop("maxCaseCount", UNSET)

        process_mining_activity_performance_extrema = cls(
            min_mean_duration_ms=min_mean_duration_ms,
            max_mean_duration_ms=max_mean_duration_ms,
            min_median_duration_ms=min_median_duration_ms,
            max_median_duration_ms=max_median_duration_ms,
            min_total_duration_ms=min_total_duration_ms,
            max_total_duration_ms=max_total_duration_ms,
            min_count=min_count,
            max_count=max_count,
            min_case_count=min_case_count,
            max_case_count=max_case_count,
        )

        process_mining_activity_performance_extrema.additional_properties = d
        return process_mining_activity_performance_extrema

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
