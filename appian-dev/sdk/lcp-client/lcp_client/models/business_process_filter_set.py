from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.business_process_filter_set_filter_combination import BusinessProcessFilterSetFilterCombination

if TYPE_CHECKING:
    from ..models.business_process_filter import BusinessProcessFilter


T = TypeVar("T", bound="BusinessProcessFilterSet")


@_attrs_define
class BusinessProcessFilterSet:
    """A complete filter configuration for a dataset, including the combination
    mode and the list of filters.

        Attributes:
            filter_combination (BusinessProcessFilterSetFilterCombination): How to combine multiple filters — AND (all must
                match) or OR (any must match).
            filters (list[BusinessProcessFilter]):
    """

    filter_combination: BusinessProcessFilterSetFilterCombination
    filters: list[BusinessProcessFilter]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        filter_combination = self.filter_combination.value

        filters = []
        for filters_item_data in self.filters:
            filters_item = filters_item_data.to_dict()
            filters.append(filters_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "filterCombination": filter_combination,
                "filters": filters,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.business_process_filter import BusinessProcessFilter  # noqa: PLC0415

        d = dict(src_dict)
        filter_combination = BusinessProcessFilterSetFilterCombination(d.pop("filterCombination"))

        filters = []
        _filters = d.pop("filters")
        for filters_item_data in _filters:
            filters_item = BusinessProcessFilter.from_dict(filters_item_data)

            filters.append(filters_item)

        business_process_filter_set = cls(
            filter_combination=filter_combination,
            filters=filters,
        )

        business_process_filter_set.additional_properties = d
        return business_process_filter_set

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
