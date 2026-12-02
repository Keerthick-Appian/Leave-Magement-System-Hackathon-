from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ReportSort")


@_attrs_define
class ReportSort:
    """
    Attributes:
        field_query_info (list[str] | Unset):
        ascending (bool | Unset):
    """

    field_query_info: list[str] | Unset = UNSET
    ascending: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        field_query_info: list[str] | Unset = UNSET
        if not isinstance(self.field_query_info, Unset):
            field_query_info = self.field_query_info

        ascending = self.ascending

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if field_query_info is not UNSET:
            field_dict["fieldQueryInfo"] = field_query_info
        if ascending is not UNSET:
            field_dict["ascending"] = ascending

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        field_query_info = cast(list[str], d.pop("fieldQueryInfo", UNSET))

        ascending = d.pop("ascending", UNSET)

        report_sort = cls(
            field_query_info=field_query_info,
            ascending=ascending,
        )

        report_sort.additional_properties = d
        return report_sort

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
