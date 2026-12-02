from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="DataSourceSummary")


@_attrs_define
class DataSourceSummary:
    """
    Attributes:
        data_source_name (str | Unset): The identifier the write paths take as `dataSourceName` — a JNDI-style key.
            Appian's own model calls this a uuid; it is not one. Example: jdbc/Appian.
        display_name (str | Unset): The data source's label in the admin console. Example: Appian Business Data Source.
        database_type (str | Unset): The database product, when it could be determined. Example: MariaDB.
        default_schema (str | Unset): The schema table listing searches when none is named. Example: appian.
    """

    data_source_name: str | Unset = UNSET
    display_name: str | Unset = UNSET
    database_type: str | Unset = UNSET
    default_schema: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        data_source_name = self.data_source_name

        display_name = self.display_name

        database_type = self.database_type

        default_schema = self.default_schema

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if data_source_name is not UNSET:
            field_dict["dataSourceName"] = data_source_name
        if display_name is not UNSET:
            field_dict["displayName"] = display_name
        if database_type is not UNSET:
            field_dict["databaseType"] = database_type
        if default_schema is not UNSET:
            field_dict["defaultSchema"] = default_schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        data_source_name = d.pop("dataSourceName", UNSET)

        display_name = d.pop("displayName", UNSET)

        database_type = d.pop("databaseType", UNSET)

        default_schema = d.pop("defaultSchema", UNSET)

        data_source_summary = cls(
            data_source_name=data_source_name,
            display_name=display_name,
            database_type=database_type,
            default_schema=default_schema,
        )

        data_source_summary.additional_properties = d
        return data_source_summary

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
