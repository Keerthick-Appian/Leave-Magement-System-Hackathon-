from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.data_store_entity_mapping_columns_type_0_item import DataStoreEntityMappingColumnsType0Item


T = TypeVar("T", bound="DataStoreEntityMapping")


@_attrs_define
class DataStoreEntityMapping:
    """Where the platform keeps one entity's rows: its table, and each stored field's column. This is the platform's own
    resolved mapping (`DataStore.getEntityMapping`), the one a query of the entity uses — not the data type's
    `@Table`/`@Column` annotations, which a type need not state and which the store's `adaptingExplicitSqlNames` changes
    the reading of.

    Exactly one of `table` and `unavailable` is set. A draft store has no mapping, and reading one needs the store's
    data source; either is reported in `unavailable` rather than failing the store.

        Attributes:
            table (None | str | Unset): The table the entity's rows are in.
                 Example: ACME_EMPLOYEE.
            columns (list[DataStoreEntityMappingColumnsType0Item] | None | Unset): Each stored field and its column, in the
                type's field order. A field mapped through a relationship to another type has no column of this table and is
                left out; an embedded type's fields are named `parent.child`.
            unavailable (None | str | Unset): Why there is no mapping: the store is a draft, or the platform could not open
                it over its data source.
                 Example: the store is a draft, and the platform maps an entity only in a published store.
    """

    table: None | str | Unset = UNSET
    columns: list[DataStoreEntityMappingColumnsType0Item] | None | Unset = UNSET
    unavailable: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        table: None | str | Unset
        if isinstance(self.table, Unset):
            table = UNSET
        else:
            table = self.table

        columns: list[dict[str, Any]] | None | Unset
        if isinstance(self.columns, Unset):
            columns = UNSET
        elif isinstance(self.columns, list):
            columns = []
            for columns_type_0_item_data in self.columns:
                columns_type_0_item = columns_type_0_item_data.to_dict()
                columns.append(columns_type_0_item)

        else:
            columns = self.columns

        unavailable: None | str | Unset
        if isinstance(self.unavailable, Unset):
            unavailable = UNSET
        else:
            unavailable = self.unavailable

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if table is not UNSET:
            field_dict["table"] = table
        if columns is not UNSET:
            field_dict["columns"] = columns
        if unavailable is not UNSET:
            field_dict["unavailable"] = unavailable

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.data_store_entity_mapping_columns_type_0_item import DataStoreEntityMappingColumnsType0Item  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_table(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        table = _parse_table(d.pop("table", UNSET))

        def _parse_columns(data: object) -> list[DataStoreEntityMappingColumnsType0Item] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                columns_type_0 = []
                _columns_type_0 = data
                for columns_type_0_item_data in _columns_type_0:
                    columns_type_0_item = DataStoreEntityMappingColumnsType0Item.from_dict(columns_type_0_item_data)

                    columns_type_0.append(columns_type_0_item)

                return columns_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[DataStoreEntityMappingColumnsType0Item] | None | Unset, data)

        columns = _parse_columns(d.pop("columns", UNSET))

        def _parse_unavailable(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unavailable = _parse_unavailable(d.pop("unavailable", UNSET))

        data_store_entity_mapping = cls(
            table=table,
            columns=columns,
            unavailable=unavailable,
        )

        data_store_entity_mapping.additional_properties = d
        return data_store_entity_mapping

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
