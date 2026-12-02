from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.record_type_search_field import RecordTypeSearchField


T = TypeVar("T", bound="RecordTypeSearchConfig")


@_attrs_define
class RecordTypeSearchConfig:
    """A record type's search configuration: which of its field values a search box matches, and what the box says before
    anybody types.

    Read-only — no create or update request accepts one. It is reported because it is the only place the answer lives:
    the fields a typed term is matched against are not the record list's or the grid's columns, so a caller rendering a
    search box cannot derive them.

        Attributes:
            search_fields_source (str | Unset): Where the searched fields come from. `DEFAULT` is the platform's own choice
                and leaves `searchFields` absent; `STATIC` means the designer picked the list.

                Reported as the string Appian stores rather than as an enum of this API's own, so a member added to the
                platform's vocabulary (`RecordTypePropertySource`) reaches a caller as itself instead of falling through to a
                default. The values seen to date are `DEFAULT`, `DERIVED`, `STATIC`, `EXPRESSION` and `TRANSLATION_STRING`.
                 Example: STATIC.
            placeholder_source (str | Unset): Where the search box's placeholder text comes from. `DEFAULT` is the
                platform's wording and leaves `placeholder` absent; `EXPRESSION` means `placeholder` holds one. Same vocabulary
                as `searchFieldsSource`, and note that a placeholder pointing at a translation string is stored `EXPRESSION`
                with a `#"urn:appian:translation-string:v1:{uuid}"` payload rather than `TRANSLATION_STRING`.
                 Example: EXPRESSION.
            placeholder (str | Unset): An Appian SAIL expression. Validated on create/update via two-pass validation (parse
                + eval). Invalid expressions are rejected with HTTP 400.
            search_fields (list[RecordTypeSearchField] | Unset): The fields searched, in configured order. Absent when
                `searchFieldsSource` is `DEFAULT`.
    """

    search_fields_source: str | Unset = UNSET
    placeholder_source: str | Unset = UNSET
    placeholder: str | Unset = UNSET
    search_fields: list[RecordTypeSearchField] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        search_fields_source = self.search_fields_source

        placeholder_source = self.placeholder_source

        placeholder = self.placeholder

        search_fields: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.search_fields, Unset):
            search_fields = []
            for search_fields_item_data in self.search_fields:
                search_fields_item = search_fields_item_data.to_dict()
                search_fields.append(search_fields_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if search_fields_source is not UNSET:
            field_dict["searchFieldsSource"] = search_fields_source
        if placeholder_source is not UNSET:
            field_dict["placeholderSource"] = placeholder_source
        if placeholder is not UNSET:
            field_dict["placeholder"] = placeholder
        if search_fields is not UNSET:
            field_dict["searchFields"] = search_fields

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.record_type_search_field import RecordTypeSearchField  # noqa: PLC0415

        d = dict(src_dict)
        search_fields_source = d.pop("searchFieldsSource", UNSET)

        placeholder_source = d.pop("placeholderSource", UNSET)

        placeholder = d.pop("placeholder", UNSET)

        _search_fields = d.pop("searchFields", UNSET)
        search_fields: list[RecordTypeSearchField] | Unset = UNSET
        if _search_fields is not UNSET:
            search_fields = []
            for search_fields_item_data in _search_fields:
                search_fields_item = RecordTypeSearchField.from_dict(search_fields_item_data)

                search_fields.append(search_fields_item)

        record_type_search_config = cls(
            search_fields_source=search_fields_source,
            placeholder_source=placeholder_source,
            placeholder=placeholder,
            search_fields=search_fields,
        )

        record_type_search_config.additional_properties = d
        return record_type_search_config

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
