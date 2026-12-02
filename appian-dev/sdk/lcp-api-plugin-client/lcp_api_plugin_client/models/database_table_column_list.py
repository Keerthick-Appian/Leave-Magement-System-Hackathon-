from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.database_column import DatabaseColumn
    from ..models.record_source_eligibility import RecordSourceEligibility


T = TypeVar("T", bound="DatabaseTableColumnList")


@_attrs_define
class DatabaseTableColumnList:
    """One table's columns and whether it can back a record type. Not paged, unlike the table listing: choosing which
    columns to map needs the whole set in front of the caller, and `primaryKeyColumns` and `eligibility` describe the
    table rather than a page of it.

        Attributes:
            data_source_name (str | Unset):  Example: jdbc/Appian.
            schema (str | Unset):  Example: appian.
            table_name (str | Unset):  Example: customer.
            primary_key_columns (list[str] | Unset): More than one means a composite key, which no record type can be built
                on. Example: ['id'].
            eligibility (RecordSourceEligibility | Unset): The same verdict the write paths reach, so it can be checked
                before writing.
            columns (list[DatabaseColumn] | Unset):
            total (int | Unset): How many columns the table has — always the length of `columns`. Example: 2.
    """

    data_source_name: str | Unset = UNSET
    schema: str | Unset = UNSET
    table_name: str | Unset = UNSET
    primary_key_columns: list[str] | Unset = UNSET
    eligibility: RecordSourceEligibility | Unset = UNSET
    columns: list[DatabaseColumn] | Unset = UNSET
    total: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        data_source_name = self.data_source_name

        schema = self.schema

        table_name = self.table_name

        primary_key_columns: list[str] | Unset = UNSET
        if not isinstance(self.primary_key_columns, Unset):
            primary_key_columns = self.primary_key_columns

        eligibility: dict[str, Any] | Unset = UNSET
        if not isinstance(self.eligibility, Unset):
            eligibility = self.eligibility.to_dict()

        columns: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.columns, Unset):
            columns = []
            for columns_item_data in self.columns:
                columns_item = columns_item_data.to_dict()
                columns.append(columns_item)

        total = self.total

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if data_source_name is not UNSET:
            field_dict["dataSourceName"] = data_source_name
        if schema is not UNSET:
            field_dict["schema"] = schema
        if table_name is not UNSET:
            field_dict["tableName"] = table_name
        if primary_key_columns is not UNSET:
            field_dict["primaryKeyColumns"] = primary_key_columns
        if eligibility is not UNSET:
            field_dict["eligibility"] = eligibility
        if columns is not UNSET:
            field_dict["columns"] = columns
        if total is not UNSET:
            field_dict["total"] = total

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.database_column import DatabaseColumn  # noqa: PLC0415
        from ..models.record_source_eligibility import RecordSourceEligibility  # noqa: PLC0415

        d = dict(src_dict)
        data_source_name = d.pop("dataSourceName", UNSET)

        schema = d.pop("schema", UNSET)

        table_name = d.pop("tableName", UNSET)

        primary_key_columns = cast(list[str], d.pop("primaryKeyColumns", UNSET))

        _eligibility = d.pop("eligibility", UNSET)
        eligibility: RecordSourceEligibility | Unset
        if isinstance(_eligibility, Unset):
            eligibility = UNSET
        else:
            eligibility = RecordSourceEligibility.from_dict(_eligibility)

        _columns = d.pop("columns", UNSET)
        columns: list[DatabaseColumn] | Unset = UNSET
        if _columns is not UNSET:
            columns = []
            for columns_item_data in _columns:
                columns_item = DatabaseColumn.from_dict(columns_item_data)

                columns.append(columns_item)

        total = d.pop("total", UNSET)

        database_table_column_list = cls(
            data_source_name=data_source_name,
            schema=schema,
            table_name=table_name,
            primary_key_columns=primary_key_columns,
            eligibility=eligibility,
            columns=columns,
            total=total,
        )

        database_table_column_list.additional_properties = d
        return database_table_column_list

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
