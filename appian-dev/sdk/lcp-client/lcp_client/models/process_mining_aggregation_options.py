from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ProcessMiningAggregationOptions")


@_attrs_define
class ProcessMiningAggregationOptions:
    """
    Attributes:
        max_amount_attributes (int | Unset): Max groups to show individually (rest in "other")
        sort (str | Unset): Sort order. Format: [+|-]fieldName. Supported fields: count, numericValue, natural. Prefix
            with sort column index for multi-metric (e.g. '0:-count'). Default: '-count'.
        limit (int | Unset):  Default: 50.
        offset (int | Unset): Number of results to skip. Must be a multiple of limit. Default: 0.
    """

    max_amount_attributes: int | Unset = UNSET
    sort: str | Unset = "-count"
    limit: int | Unset = 50
    offset: int | Unset = 0
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        max_amount_attributes = self.max_amount_attributes

        sort = self.sort

        limit = self.limit

        offset = self.offset

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if max_amount_attributes is not UNSET:
            field_dict["maxAmountAttributes"] = max_amount_attributes
        if sort is not UNSET:
            field_dict["sort"] = sort
        if limit is not UNSET:
            field_dict["limit"] = limit
        if offset is not UNSET:
            field_dict["offset"] = offset

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        max_amount_attributes = d.pop("maxAmountAttributes", UNSET)

        sort = d.pop("sort", UNSET)

        limit = d.pop("limit", UNSET)

        offset = d.pop("offset", UNSET)

        process_mining_aggregation_options = cls(
            max_amount_attributes=max_amount_attributes,
            sort=sort,
            limit=limit,
            offset=offset,
        )

        process_mining_aggregation_options.additional_properties = d
        return process_mining_aggregation_options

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
