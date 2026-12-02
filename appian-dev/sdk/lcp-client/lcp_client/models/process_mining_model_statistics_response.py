from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.process_mining_activity_performance_extrema import ProcessMiningActivityPerformanceExtrema
    from ..models.process_mining_direct_follower_performance_statistics import (
        ProcessMiningDirectFollowerPerformanceStatistics,
    )
    from ..models.process_mining_model_statistics_response_activity_performance_statistics import (
        ProcessMiningModelStatisticsResponseActivityPerformanceStatistics,
    )


T = TypeVar("T", bound="ProcessMiningModelStatisticsResponse")


@_attrs_define
class ProcessMiningModelStatisticsResponse:
    """
    Attributes:
        activity_performance_statistics (ProcessMiningModelStatisticsResponseActivityPerformanceStatistics):
        direct_follower_performance_statistics (ProcessMiningDirectFollowerPerformanceStatistics):
        effective_edge_threshold (float):
        activity_performance_extrema (ProcessMiningActivityPerformanceExtrema | Unset):
    """

    activity_performance_statistics: ProcessMiningModelStatisticsResponseActivityPerformanceStatistics
    direct_follower_performance_statistics: ProcessMiningDirectFollowerPerformanceStatistics
    effective_edge_threshold: float
    activity_performance_extrema: ProcessMiningActivityPerformanceExtrema | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        activity_performance_statistics = self.activity_performance_statistics.to_dict()

        direct_follower_performance_statistics = self.direct_follower_performance_statistics.to_dict()

        effective_edge_threshold = self.effective_edge_threshold

        activity_performance_extrema: dict[str, Any] | Unset = UNSET
        if not isinstance(self.activity_performance_extrema, Unset):
            activity_performance_extrema = self.activity_performance_extrema.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "activityPerformanceStatistics": activity_performance_statistics,
                "directFollowerPerformanceStatistics": direct_follower_performance_statistics,
                "effectiveEdgeThreshold": effective_edge_threshold,
            }
        )
        if activity_performance_extrema is not UNSET:
            field_dict["activityPerformanceExtrema"] = activity_performance_extrema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.process_mining_activity_performance_extrema import ProcessMiningActivityPerformanceExtrema  # noqa: PLC0415
        from ..models.process_mining_direct_follower_performance_statistics import (
            ProcessMiningDirectFollowerPerformanceStatistics,  # noqa: PLC0415
        )
        from ..models.process_mining_model_statistics_response_activity_performance_statistics import (
            ProcessMiningModelStatisticsResponseActivityPerformanceStatistics,  # noqa: PLC0415
        )

        d = dict(src_dict)
        activity_performance_statistics = ProcessMiningModelStatisticsResponseActivityPerformanceStatistics.from_dict(
            d.pop("activityPerformanceStatistics")
        )

        direct_follower_performance_statistics = ProcessMiningDirectFollowerPerformanceStatistics.from_dict(
            d.pop("directFollowerPerformanceStatistics")
        )

        effective_edge_threshold = d.pop("effectiveEdgeThreshold")

        _activity_performance_extrema = d.pop("activityPerformanceExtrema", UNSET)
        activity_performance_extrema: ProcessMiningActivityPerformanceExtrema | Unset
        if isinstance(_activity_performance_extrema, Unset):
            activity_performance_extrema = UNSET
        else:
            activity_performance_extrema = ProcessMiningActivityPerformanceExtrema.from_dict(
                _activity_performance_extrema
            )

        process_mining_model_statistics_response = cls(
            activity_performance_statistics=activity_performance_statistics,
            direct_follower_performance_statistics=direct_follower_performance_statistics,
            effective_edge_threshold=effective_edge_threshold,
            activity_performance_extrema=activity_performance_extrema,
        )

        process_mining_model_statistics_response.additional_properties = d
        return process_mining_model_statistics_response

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
