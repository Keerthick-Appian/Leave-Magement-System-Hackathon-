from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="RecordTypeSearchSummary")


@_attrs_define
class RecordTypeSearchSummary:
    """The search box settings of a record type's record list, reduced to whether each was customized — what the design
    quality checks need. Reported as RecordType.searchConfig. Its own schema rather than inline so that a generated
    client does not name the inline object RecordTypeSearchConfig, which is the schema behind
    RecordType.searchConfiguration.

        Attributes:
            show_search_box (bool | Unset): Whether the search box is shown on the record list.
            search_fields_customized (bool | Unset): Whether search fields have been explicitly configured (true) or use the
                automatic default (false).
            search_placeholder_customized (bool | Unset): Whether the search placeholder text has been explicitly configured
                (true) or uses the default (false).
            search_placeholder (str | Unset): Custom placeholder text shown in the search box. Null if using the default.
    """

    show_search_box: bool | Unset = UNSET
    search_fields_customized: bool | Unset = UNSET
    search_placeholder_customized: bool | Unset = UNSET
    search_placeholder: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        show_search_box = self.show_search_box

        search_fields_customized = self.search_fields_customized

        search_placeholder_customized = self.search_placeholder_customized

        search_placeholder = self.search_placeholder

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if show_search_box is not UNSET:
            field_dict["showSearchBox"] = show_search_box
        if search_fields_customized is not UNSET:
            field_dict["searchFieldsCustomized"] = search_fields_customized
        if search_placeholder_customized is not UNSET:
            field_dict["searchPlaceholderCustomized"] = search_placeholder_customized
        if search_placeholder is not UNSET:
            field_dict["searchPlaceholder"] = search_placeholder

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        show_search_box = d.pop("showSearchBox", UNSET)

        search_fields_customized = d.pop("searchFieldsCustomized", UNSET)

        search_placeholder_customized = d.pop("searchPlaceholderCustomized", UNSET)

        search_placeholder = d.pop("searchPlaceholder", UNSET)

        record_type_search_summary = cls(
            show_search_box=show_search_box,
            search_fields_customized=search_fields_customized,
            search_placeholder_customized=search_placeholder_customized,
            search_placeholder=search_placeholder,
        )

        record_type_search_summary.additional_properties = d
        return record_type_search_summary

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
