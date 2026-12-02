from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.report_user_filter_config_type import ReportUserFilterConfigType
from ..types import UNSET, Unset

T = TypeVar("T", bound="ReportUserFilterConfig")


@_attrs_define
class ReportUserFilterConfig:
    """
    Attributes:
        type_ (ReportUserFilterConfigType | Unset):
        field_query_info (list[str] | Unset):
        selected_values (list[str] | Unset):
    """

    type_: ReportUserFilterConfigType | Unset = UNSET
    field_query_info: list[str] | Unset = UNSET
    selected_values: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_.value

        field_query_info: list[str] | Unset = UNSET
        if not isinstance(self.field_query_info, Unset):
            field_query_info = self.field_query_info

        selected_values: list[str] | Unset = UNSET
        if not isinstance(self.selected_values, Unset):
            selected_values = self.selected_values

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if type_ is not UNSET:
            field_dict["type"] = type_
        if field_query_info is not UNSET:
            field_dict["fieldQueryInfo"] = field_query_info
        if selected_values is not UNSET:
            field_dict["selectedValues"] = selected_values

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _type_ = d.pop("type", UNSET)
        type_: ReportUserFilterConfigType | Unset
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = ReportUserFilterConfigType(_type_)

        field_query_info = cast(list[str], d.pop("fieldQueryInfo", UNSET))

        selected_values = cast(list[str], d.pop("selectedValues", UNSET))

        report_user_filter_config = cls(
            type_=type_,
            field_query_info=field_query_info,
            selected_values=selected_values,
        )

        report_user_filter_config.additional_properties = d
        return report_user_filter_config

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
