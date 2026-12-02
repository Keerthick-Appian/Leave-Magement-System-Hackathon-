from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.source_field_mapping import SourceFieldMapping


T = TypeVar("T", bound="ChangeRecordTypeSourceRequest")


@_attrs_define
class ChangeRecordTypeSourceRequest:
    """The table to move a database-backed record type onto, and how to reconcile its fields with that table's columns.

    Attributes:
        table_name (str): The table or view to move the record type onto, from `GET /data-sources/tables`. Example:
            customer_v2.
        data_source_name (str | Unset): The data source the target table is in, from `GET /data-sources`. Defaults to
            the data source the record type already reads, so a move within one database need not name it.
             Example: jdbc/Appian.
        schema (str | Unset): The schema the target table is in. Defaults to the data source's default schema. Example:
            public.
        record_id_column (str | Unset): The column that identifies a row, required only when the target has no primary
            key (a view, typically). Ignored when the target has one.
             Example: customer_code.
        field_mappings (list[SourceFieldMapping] | Unset): Explicit column choices, applied before any automatic
            matching. This is how a field moves onto a differently-named column, and how a target column is left unmapped.
        add_new_columns_as_fields (bool | Unset): Whether target columns that no field reads become new fields. Defaults
            to false, for the same reason `POST /record-types` requires `fieldMappings` on an existing table: a record
            type's fields are rarely one per column, so a column nothing asked for is reported under `columnsIgnored` rather
            than added. Name the columns you want in `fieldMappings`, or set this to true to map every one of them. The
            record id column is added either way, because a record type cannot be left without a record id.
             Default: False.
        dry_run (bool | Unset): When true, the same report — and every refusal — is produced without writing anything.
            How a caller discovers which fields it has to delete before a move can succeed.
             Default: False.
        version_id (str | Unset): Current version ID for optimistic concurrency control. When supplied and stale, the
            request is refused with a 409.
    """

    table_name: str
    data_source_name: str | Unset = UNSET
    schema: str | Unset = UNSET
    record_id_column: str | Unset = UNSET
    field_mappings: list[SourceFieldMapping] | Unset = UNSET
    add_new_columns_as_fields: bool | Unset = False
    dry_run: bool | Unset = False
    version_id: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        table_name = self.table_name

        data_source_name = self.data_source_name

        schema = self.schema

        record_id_column = self.record_id_column

        field_mappings: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.field_mappings, Unset):
            field_mappings = []
            for field_mappings_item_data in self.field_mappings:
                field_mappings_item = field_mappings_item_data.to_dict()
                field_mappings.append(field_mappings_item)

        add_new_columns_as_fields = self.add_new_columns_as_fields

        dry_run = self.dry_run

        version_id = self.version_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "tableName": table_name,
            }
        )
        if data_source_name is not UNSET:
            field_dict["dataSourceName"] = data_source_name
        if schema is not UNSET:
            field_dict["schema"] = schema
        if record_id_column is not UNSET:
            field_dict["recordIdColumn"] = record_id_column
        if field_mappings is not UNSET:
            field_dict["fieldMappings"] = field_mappings
        if add_new_columns_as_fields is not UNSET:
            field_dict["addNewColumnsAsFields"] = add_new_columns_as_fields
        if dry_run is not UNSET:
            field_dict["dryRun"] = dry_run
        if version_id is not UNSET:
            field_dict["versionId"] = version_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.source_field_mapping import SourceFieldMapping  # noqa: PLC0415

        d = dict(src_dict)
        table_name = d.pop("tableName")

        data_source_name = d.pop("dataSourceName", UNSET)

        schema = d.pop("schema", UNSET)

        record_id_column = d.pop("recordIdColumn", UNSET)

        _field_mappings = d.pop("fieldMappings", UNSET)
        field_mappings: list[SourceFieldMapping] | Unset = UNSET
        if _field_mappings is not UNSET:
            field_mappings = []
            for field_mappings_item_data in _field_mappings:
                field_mappings_item = SourceFieldMapping.from_dict(field_mappings_item_data)

                field_mappings.append(field_mappings_item)

        add_new_columns_as_fields = d.pop("addNewColumnsAsFields", UNSET)

        dry_run = d.pop("dryRun", UNSET)

        version_id = d.pop("versionId", UNSET)

        change_record_type_source_request = cls(
            table_name=table_name,
            data_source_name=data_source_name,
            schema=schema,
            record_id_column=record_id_column,
            field_mappings=field_mappings,
            add_new_columns_as_fields=add_new_columns_as_fields,
            dry_run=dry_run,
            version_id=version_id,
        )

        return change_record_type_source_request
