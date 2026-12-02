from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.database_table_summary_source_type import DatabaseTableSummarySourceType
from ..types import UNSET, Unset

T = TypeVar("T", bound="DatabaseTableSummary")


@_attrs_define
class DatabaseTableSummary:
    """
    Attributes:
        name (str | Unset):  Example: customer.
        display_name (str | Unset): Present only when the database reports one.
        schema (str | Unset):  Example: appian.
        source_type (DatabaseTableSummarySourceType | Unset): A view can back a record type, but has no primary key, so
            it needs an explicit `recordIdColumn`. Example: TABLE.
    """

    name: str | Unset = UNSET
    display_name: str | Unset = UNSET
    schema: str | Unset = UNSET
    source_type: DatabaseTableSummarySourceType | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        display_name = self.display_name

        schema = self.schema

        source_type: str | Unset = UNSET
        if not isinstance(self.source_type, Unset):
            source_type = self.source_type.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if display_name is not UNSET:
            field_dict["displayName"] = display_name
        if schema is not UNSET:
            field_dict["schema"] = schema
        if source_type is not UNSET:
            field_dict["sourceType"] = source_type

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name", UNSET)

        display_name = d.pop("displayName", UNSET)

        schema = d.pop("schema", UNSET)

        _source_type = d.pop("sourceType", UNSET)
        source_type: DatabaseTableSummarySourceType | Unset
        if isinstance(_source_type, Unset):
            source_type = UNSET
        else:
            source_type = DatabaseTableSummarySourceType(_source_type)

        database_table_summary = cls(
            name=name,
            display_name=display_name,
            schema=schema,
            source_type=source_type,
        )

        database_table_summary.additional_properties = d
        return database_table_summary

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
