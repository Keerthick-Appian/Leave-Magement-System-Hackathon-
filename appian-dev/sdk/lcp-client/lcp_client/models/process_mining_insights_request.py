from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.process_mining_filter_set import ProcessMiningFilterSet
    from ..models.process_mining_generate_insights_request import ProcessMiningGenerateInsightsRequest


T = TypeVar("T", bound="ProcessMiningInsightsRequest")


@_attrs_define
class ProcessMiningInsightsRequest:
    """Contains one or more KPI insight requests with optional shared filters.

    Attributes:
        kpis (list[ProcessMiningGenerateInsightsRequest]):
        filters (ProcessMiningFilterSet | Unset): Set of filters for Cases, Events, and Followers
    """

    kpis: list[ProcessMiningGenerateInsightsRequest]
    filters: ProcessMiningFilterSet | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        kpis = []
        for kpis_item_data in self.kpis:
            kpis_item = kpis_item_data.to_dict()
            kpis.append(kpis_item)

        filters: dict[str, Any] | Unset = UNSET
        if not isinstance(self.filters, Unset):
            filters = self.filters.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "kpis": kpis,
            }
        )
        if filters is not UNSET:
            field_dict["filters"] = filters

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.process_mining_filter_set import ProcessMiningFilterSet  # noqa: PLC0415
        from ..models.process_mining_generate_insights_request import ProcessMiningGenerateInsightsRequest  # noqa: PLC0415

        d = dict(src_dict)
        kpis = []
        _kpis = d.pop("kpis")
        for kpis_item_data in _kpis:
            kpis_item = ProcessMiningGenerateInsightsRequest.from_dict(kpis_item_data)

            kpis.append(kpis_item)

        _filters = d.pop("filters", UNSET)
        filters: ProcessMiningFilterSet | Unset
        if isinstance(_filters, Unset):
            filters = UNSET
        else:
            filters = ProcessMiningFilterSet.from_dict(_filters)

        process_mining_insights_request = cls(
            kpis=kpis,
            filters=filters,
        )

        process_mining_insights_request.additional_properties = d
        return process_mining_insights_request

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
