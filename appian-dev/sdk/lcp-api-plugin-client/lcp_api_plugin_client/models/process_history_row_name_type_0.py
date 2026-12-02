from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="ProcessHistoryRowNameType0")


@_attrs_define
class ProcessHistoryRowNameType0:
    """The row's display name as a map of locale to text, where the engine recorded a localized one. Null otherwise —
    including when the name is an expression or plain text, which are reported as `nameExpression` and `nameText`. At
    most one of the three is ever populated.

        Example:
            {'en_US': 'Total'}

    """

    additional_properties: dict[str, str] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        process_history_row_name_type_0 = cls()

        process_history_row_name_type_0.additional_properties = d
        return process_history_row_name_type_0

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> str:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: str) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
