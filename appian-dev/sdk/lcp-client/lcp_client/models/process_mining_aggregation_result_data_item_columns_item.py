from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.process_mining_aggregation_result_data_item_columns_item_datatype import (
    ProcessMiningAggregationResultDataItemColumnsItemDatatype,
)
from ..models.process_mining_aggregation_result_data_item_columns_item_type import (
    ProcessMiningAggregationResultDataItemColumnsItemType,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="ProcessMiningAggregationResultDataItemColumnsItem")


@_attrs_define
class ProcessMiningAggregationResultDataItemColumnsItem:
    """
    Attributes:
        type_ (ProcessMiningAggregationResultDataItemColumnsItemType | Unset):
        name (str | Unset):
        attribute (str | Unset):
        datatype (ProcessMiningAggregationResultDataItemColumnsItemDatatype | Unset):
        values (list[Any] | Unset): Column values. Type depends on datatype field (Int64 -> integers, Float64 ->
            numbers, Utf8 -> strings). Null entries represent missing values.
    """

    type_: ProcessMiningAggregationResultDataItemColumnsItemType | Unset = UNSET
    name: str | Unset = UNSET
    attribute: str | Unset = UNSET
    datatype: ProcessMiningAggregationResultDataItemColumnsItemDatatype | Unset = UNSET
    values: list[Any] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_.value

        name = self.name

        attribute = self.attribute

        datatype: str | Unset = UNSET
        if not isinstance(self.datatype, Unset):
            datatype = self.datatype.value

        values: list[Any] | Unset = UNSET
        if not isinstance(self.values, Unset):
            values = self.values

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if type_ is not UNSET:
            field_dict["type"] = type_
        if name is not UNSET:
            field_dict["name"] = name
        if attribute is not UNSET:
            field_dict["attribute"] = attribute
        if datatype is not UNSET:
            field_dict["datatype"] = datatype
        if values is not UNSET:
            field_dict["values"] = values

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _type_ = d.pop("type", UNSET)
        type_: ProcessMiningAggregationResultDataItemColumnsItemType | Unset
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = ProcessMiningAggregationResultDataItemColumnsItemType(_type_)

        name = d.pop("name", UNSET)

        attribute = d.pop("attribute", UNSET)

        _datatype = d.pop("datatype", UNSET)
        datatype: ProcessMiningAggregationResultDataItemColumnsItemDatatype | Unset
        if isinstance(_datatype, Unset):
            datatype = UNSET
        else:
            datatype = ProcessMiningAggregationResultDataItemColumnsItemDatatype(_datatype)

        values = cast(list[Any], d.pop("values", UNSET))

        process_mining_aggregation_result_data_item_columns_item = cls(
            type_=type_,
            name=name,
            attribute=attribute,
            datatype=datatype,
            values=values,
        )

        process_mining_aggregation_result_data_item_columns_item.additional_properties = d
        return process_mining_aggregation_result_data_item_columns_item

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
