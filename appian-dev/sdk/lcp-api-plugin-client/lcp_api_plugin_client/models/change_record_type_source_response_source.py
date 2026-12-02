from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ChangeRecordTypeSourceResponseSource")


@_attrs_define
class ChangeRecordTypeSourceResponseSource:
    """The table the record type now reads.

    Attributes:
        data_source_name (str | Unset):  Example: jdbc/Appian.
        schema (str | Unset): Present only when a schema was named or resolved. Example: public.
        table_name (str | Unset):  Example: customer_v2.
        is_view (bool | Unset): True when the target is a view rather than a table. Example: False.
        source_uuid (str | Unset): The stored source identifier, `[schema.]table@dataSourceName`. Example:
            customer_v2@jdbc/Appian.
    """

    data_source_name: str | Unset = UNSET
    schema: str | Unset = UNSET
    table_name: str | Unset = UNSET
    is_view: bool | Unset = UNSET
    source_uuid: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        data_source_name = self.data_source_name

        schema = self.schema

        table_name = self.table_name

        is_view = self.is_view

        source_uuid = self.source_uuid

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if data_source_name is not UNSET:
            field_dict["dataSourceName"] = data_source_name
        if schema is not UNSET:
            field_dict["schema"] = schema
        if table_name is not UNSET:
            field_dict["tableName"] = table_name
        if is_view is not UNSET:
            field_dict["isView"] = is_view
        if source_uuid is not UNSET:
            field_dict["sourceUuid"] = source_uuid

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        data_source_name = d.pop("dataSourceName", UNSET)

        schema = d.pop("schema", UNSET)

        table_name = d.pop("tableName", UNSET)

        is_view = d.pop("isView", UNSET)

        source_uuid = d.pop("sourceUuid", UNSET)

        change_record_type_source_response_source = cls(
            data_source_name=data_source_name,
            schema=schema,
            table_name=table_name,
            is_view=is_view,
            source_uuid=source_uuid,
        )

        change_record_type_source_response_source.additional_properties = d
        return change_record_type_source_response_source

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
