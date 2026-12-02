from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.process_mining_direct_follower_performance import ProcessMiningDirectFollowerPerformance


T = TypeVar("T", bound="ProcessMiningDirectFollowerPerformanceStatistics")


@_attrs_define
class ProcessMiningDirectFollowerPerformanceStatistics:
    """
    Attributes:
        direct_followers (list[ProcessMiningDirectFollowerPerformance]):
        max_mean_duration_ms (int):
        min_mean_duration_ms (int):
        max_median_duration_ms (int):
        min_median_duration_ms (int):
        max_count (int):
        min_count (int):
    """

    direct_followers: list[ProcessMiningDirectFollowerPerformance]
    max_mean_duration_ms: int
    min_mean_duration_ms: int
    max_median_duration_ms: int
    min_median_duration_ms: int
    max_count: int
    min_count: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        direct_followers = []
        for direct_followers_item_data in self.direct_followers:
            direct_followers_item = direct_followers_item_data.to_dict()
            direct_followers.append(direct_followers_item)

        max_mean_duration_ms = self.max_mean_duration_ms

        min_mean_duration_ms = self.min_mean_duration_ms

        max_median_duration_ms = self.max_median_duration_ms

        min_median_duration_ms = self.min_median_duration_ms

        max_count = self.max_count

        min_count = self.min_count

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "directFollowers": direct_followers,
                "maxMeanDurationMs": max_mean_duration_ms,
                "minMeanDurationMs": min_mean_duration_ms,
                "maxMedianDurationMs": max_median_duration_ms,
                "minMedianDurationMs": min_median_duration_ms,
                "maxCount": max_count,
                "minCount": min_count,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.process_mining_direct_follower_performance import ProcessMiningDirectFollowerPerformance  # noqa: PLC0415

        d = dict(src_dict)
        direct_followers = []
        _direct_followers = d.pop("directFollowers")
        for direct_followers_item_data in _direct_followers:
            direct_followers_item = ProcessMiningDirectFollowerPerformance.from_dict(direct_followers_item_data)

            direct_followers.append(direct_followers_item)

        max_mean_duration_ms = d.pop("maxMeanDurationMs")

        min_mean_duration_ms = d.pop("minMeanDurationMs")

        max_median_duration_ms = d.pop("maxMedianDurationMs")

        min_median_duration_ms = d.pop("minMedianDurationMs")

        max_count = d.pop("maxCount")

        min_count = d.pop("minCount")

        process_mining_direct_follower_performance_statistics = cls(
            direct_followers=direct_followers,
            max_mean_duration_ms=max_mean_duration_ms,
            min_mean_duration_ms=min_mean_duration_ms,
            max_median_duration_ms=max_median_duration_ms,
            min_median_duration_ms=min_median_duration_ms,
            max_count=max_count,
            min_count=min_count,
        )

        process_mining_direct_follower_performance_statistics.additional_properties = d
        return process_mining_direct_follower_performance_statistics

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
