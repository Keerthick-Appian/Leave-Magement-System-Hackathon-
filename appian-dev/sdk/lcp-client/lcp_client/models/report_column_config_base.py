from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="ReportColumnConfigBase")


@_attrs_define
class ReportColumnConfigBase:
    """Common properties shared by all column config subtypes. This schema exists solely as the single source of truth for
    automated conformance tests — it is NOT referenced via allOf by the subtypes. See ADR-APAPI-0002.

        Attributes:
            column_type (str):
    """

    column_type: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        column_type = self.column_type

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "columnType": column_type,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        column_type = d.pop("columnType")

        report_column_config_base = cls(
            column_type=column_type,
        )

        report_column_config_base.additional_properties = d
        return report_column_config_base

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
