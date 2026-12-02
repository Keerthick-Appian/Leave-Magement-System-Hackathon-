from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.database_table_summary import DatabaseTableSummary


T = TypeVar("T", bound="DatabaseTableList")


@_attrs_define
class DatabaseTableList:
    """One page of the tables and views in one schema of a data source. A production schema can hold thousands of tables,
    so this listing filters on `query` and pages with `limit` and `offset`; `total` counts everything matching `query`,
    not the page.

        Attributes:
            data_source_name (str | Unset):  Example: jdbc/Appian.
            schema (str | Unset): The schema searched. Example: appian.
            default_schema (str | Unset): The schema that would have been searched had none been named. Example: appian.
            schemas (list[str] | Unset): Every schema in the data source, so a caller that named the wrong one can correct
                itself. Example: ['appian', 'warehouse'].
            tables (list[DatabaseTableSummary] | Unset): The page of tables, in the order the database reports them.
            total (int | Unset): How many tables matched `query` in this schema, before paging. Example: 2.
            limit (int | Unset): The page size applied — the requested `limit`, or 50 by default, capped at 1000. Example:
                50.
            offset (int | Unset): The offset applied. Example: 0.
    """

    data_source_name: str | Unset = UNSET
    schema: str | Unset = UNSET
    default_schema: str | Unset = UNSET
    schemas: list[str] | Unset = UNSET
    tables: list[DatabaseTableSummary] | Unset = UNSET
    total: int | Unset = UNSET
    limit: int | Unset = UNSET
    offset: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        data_source_name = self.data_source_name

        schema = self.schema

        default_schema = self.default_schema

        schemas: list[str] | Unset = UNSET
        if not isinstance(self.schemas, Unset):
            schemas = self.schemas

        tables: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.tables, Unset):
            tables = []
            for tables_item_data in self.tables:
                tables_item = tables_item_data.to_dict()
                tables.append(tables_item)

        total = self.total

        limit = self.limit

        offset = self.offset

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if data_source_name is not UNSET:
            field_dict["dataSourceName"] = data_source_name
        if schema is not UNSET:
            field_dict["schema"] = schema
        if default_schema is not UNSET:
            field_dict["defaultSchema"] = default_schema
        if schemas is not UNSET:
            field_dict["schemas"] = schemas
        if tables is not UNSET:
            field_dict["tables"] = tables
        if total is not UNSET:
            field_dict["total"] = total
        if limit is not UNSET:
            field_dict["limit"] = limit
        if offset is not UNSET:
            field_dict["offset"] = offset

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.database_table_summary import DatabaseTableSummary  # noqa: PLC0415

        d = dict(src_dict)
        data_source_name = d.pop("dataSourceName", UNSET)

        schema = d.pop("schema", UNSET)

        default_schema = d.pop("defaultSchema", UNSET)

        schemas = cast(list[str], d.pop("schemas", UNSET))

        _tables = d.pop("tables", UNSET)
        tables: list[DatabaseTableSummary] | Unset = UNSET
        if _tables is not UNSET:
            tables = []
            for tables_item_data in _tables:
                tables_item = DatabaseTableSummary.from_dict(tables_item_data)

                tables.append(tables_item)

        total = d.pop("total", UNSET)

        limit = d.pop("limit", UNSET)

        offset = d.pop("offset", UNSET)

        database_table_list = cls(
            data_source_name=data_source_name,
            schema=schema,
            default_schema=default_schema,
            schemas=schemas,
            tables=tables,
            total=total,
            limit=limit,
            offset=offset,
        )

        database_table_list.additional_properties = d
        return database_table_list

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
