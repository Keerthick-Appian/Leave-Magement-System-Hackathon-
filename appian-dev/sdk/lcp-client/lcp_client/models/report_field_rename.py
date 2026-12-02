from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ReportFieldRename")


@_attrs_define
class ReportFieldRename:
    """
    Attributes:
        query_info (list[str] | Unset):
        field_rename (str | Unset):
    """

    query_info: list[str] | Unset = UNSET
    field_rename: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        query_info: list[str] | Unset = UNSET
        if not isinstance(self.query_info, Unset):
            query_info = self.query_info

        field_rename = self.field_rename

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if query_info is not UNSET:
            field_dict["queryInfo"] = query_info
        if field_rename is not UNSET:
            field_dict["fieldRename"] = field_rename

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        query_info = cast(list[str], d.pop("queryInfo", UNSET))

        field_rename = d.pop("fieldRename", UNSET)

        report_field_rename = cls(
            query_info=query_info,
            field_rename=field_rename,
        )

        report_field_rename.additional_properties = d
        return report_field_rename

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
