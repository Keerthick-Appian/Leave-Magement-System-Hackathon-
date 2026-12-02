from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.data_source_summary import DataSourceSummary


T = TypeVar("T", bound="DataSourceList")


@_attrs_define
class DataSourceList:
    """The data sources available to record types.

    Attributes:
        data_sources (list[DataSourceSummary] | Unset):
        total (int | Unset): How many data sources there are. This listing is not paged — an environment has a handful
            of data sources, not thousands of them. Example: 1.
    """

    data_sources: list[DataSourceSummary] | Unset = UNSET
    total: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        data_sources: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.data_sources, Unset):
            data_sources = []
            for data_sources_item_data in self.data_sources:
                data_sources_item = data_sources_item_data.to_dict()
                data_sources.append(data_sources_item)

        total = self.total

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if data_sources is not UNSET:
            field_dict["dataSources"] = data_sources
        if total is not UNSET:
            field_dict["total"] = total

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.data_source_summary import DataSourceSummary  # noqa: PLC0415

        d = dict(src_dict)
        _data_sources = d.pop("dataSources", UNSET)
        data_sources: list[DataSourceSummary] | Unset = UNSET
        if _data_sources is not UNSET:
            data_sources = []
            for data_sources_item_data in _data_sources:
                data_sources_item = DataSourceSummary.from_dict(data_sources_item_data)

                data_sources.append(data_sources_item)

        total = d.pop("total", UNSET)

        data_source_list = cls(
            data_sources=data_sources,
            total=total,
        )

        data_source_list.additional_properties = d
        return data_source_list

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
