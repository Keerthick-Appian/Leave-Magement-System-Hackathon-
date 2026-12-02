from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.process_mining_filter_set import ProcessMiningFilterSet


T = TypeVar("T", bound="ProcessMiningModelStatisticsRequest")


@_attrs_define
class ProcessMiningModelStatisticsRequest:
    """
    Attributes:
        edge_threshold (float | Unset): Lower values remove infrequent paths (0.0-1.0) Default: 1.0.
        max_followers (int | Unset): Max direct followers to return
        filters (ProcessMiningFilterSet | Unset): Set of filters for Cases, Events, and Followers
    """

    edge_threshold: float | Unset = 1.0
    max_followers: int | Unset = UNSET
    filters: ProcessMiningFilterSet | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        edge_threshold = self.edge_threshold

        max_followers = self.max_followers

        filters: dict[str, Any] | Unset = UNSET
        if not isinstance(self.filters, Unset):
            filters = self.filters.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if edge_threshold is not UNSET:
            field_dict["edgeThreshold"] = edge_threshold
        if max_followers is not UNSET:
            field_dict["maxFollowers"] = max_followers
        if filters is not UNSET:
            field_dict["filters"] = filters

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.process_mining_filter_set import ProcessMiningFilterSet  # noqa: PLC0415

        d = dict(src_dict)
        edge_threshold = d.pop("edgeThreshold", UNSET)

        max_followers = d.pop("maxFollowers", UNSET)

        _filters = d.pop("filters", UNSET)
        filters: ProcessMiningFilterSet | Unset
        if isinstance(_filters, Unset):
            filters = UNSET
        else:
            filters = ProcessMiningFilterSet.from_dict(_filters)

        process_mining_model_statistics_request = cls(
            edge_threshold=edge_threshold,
            max_followers=max_followers,
            filters=filters,
        )

        process_mining_model_statistics_request.additional_properties = d
        return process_mining_model_statistics_request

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
