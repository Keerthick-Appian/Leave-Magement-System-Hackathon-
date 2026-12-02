from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.process_mining_aggregation_result_data_item_columns_item import (
        ProcessMiningAggregationResultDataItemColumnsItem,
    )


T = TypeVar("T", bound="ProcessMiningAggregationResultDataItem")


@_attrs_define
class ProcessMiningAggregationResultDataItem:
    """
    Attributes:
        columns (list[ProcessMiningAggregationResultDataItemColumnsItem] | Unset):
    """

    columns: list[ProcessMiningAggregationResultDataItemColumnsItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        columns: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.columns, Unset):
            columns = []
            for columns_item_data in self.columns:
                columns_item = columns_item_data.to_dict()
                columns.append(columns_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if columns is not UNSET:
            field_dict["columns"] = columns

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.process_mining_aggregation_result_data_item_columns_item import (
            ProcessMiningAggregationResultDataItemColumnsItem,  # noqa: PLC0415
        )

        d = dict(src_dict)
        _columns = d.pop("columns", UNSET)
        columns: list[ProcessMiningAggregationResultDataItemColumnsItem] | Unset = UNSET
        if _columns is not UNSET:
            columns = []
            for columns_item_data in _columns:
                columns_item = ProcessMiningAggregationResultDataItemColumnsItem.from_dict(columns_item_data)

                columns.append(columns_item)

        process_mining_aggregation_result_data_item = cls(
            columns=columns,
        )

        process_mining_aggregation_result_data_item.additional_properties = d
        return process_mining_aggregation_result_data_item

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
