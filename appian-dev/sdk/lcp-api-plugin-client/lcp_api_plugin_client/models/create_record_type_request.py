from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.create_record_type_request_source_type import CreateRecordTypeRequestSourceType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.record_type_field_definition import RecordTypeFieldDefinition
    from ..models.source_field_mapping import SourceFieldMapping


T = TypeVar("T", bound="CreateRecordTypeRequest")


@_attrs_define
class CreateRecordTypeRequest:
    """Request body for creating a new record type with flattened source configuration.

    Attributes:
        name (str): The singular name of the record type Example: Customer.
        source_type (CreateRecordTypeRequestSourceType): The type of data source. DATABASE connects to or creates a
            database table (use createTable to control DDL). Example: DATABASE.
        create_table (bool | Unset): DATABASE: whether Appian creates the table (mirrors the 'Create Table' checkbox in
            Appian Designer).
            When true (the default), the table is created from `fields` and an `id` primary key is added for you.
            When false, the record type is built on a table that already exists: `tableName` is required and names it, and
            `fieldMappings` is required and names the columns to map as fields — the record id column being the one that is
            mapped whether or not you name it. `fields` is refused on this path rather than ignored, since a field here has
            to name the column it reads. Use `GET /data-sources/tables/columns` to see the columns and the field name and
            type each one would map to, and to check the table can back a record type at all.
             Default: True. Example: True.
        table_name (str | Unset): DATABASE: the table to use. With `createTable: true` it is the table to create,
            defaulting to snake_case of the record type name; with `createTable: false` it is required and names the
            existing table or view to build on.
             Example: customers.
        record_id_column (str | Unset): DATABASE with `createTable: false`: the column that identifies a row, required
            only when the table has no primary key (a view, typically). Ignored when the table has one. A record type whose
            record id column carries no uniqueness constraint is created with a warning — uniqueness could not be verified.
             Example: customer_code.
        field_mappings (list[SourceFieldMapping] | Unset): DATABASE with `createTable: false`: **required**, and the
            list of columns to map as record fields — one entry per column you want, each naming it in `sourceFieldName`. A
            column with no entry becomes no field: record fields are rarely one per column of the table behind them, so
            there is no whole-table default to fall back on. Omitting `fieldMappings` is a 400.

            The record id column is mapped whether or not you name it, with a warning, because a record type cannot exist
            without a record id. Each entry may also set the field's `fieldName`, `displayName` and `type`. `GET /data-
            sources/tables/columns` reports the columns, and for each the field name, label and type an entry would default
            to.
        data_source_name (str | Unset): DATABASE: the data source the table is created in or connected to — a JNDI-style
            key such as `jdbc/Appian`. `GET /data-sources` lists the valid values with their database types. Optional when
            the environment has exactly one data source available to record types; required when it has more than one, since
            not every data source permits table creation. Omitting it where several are available returns a 400 listing the
            valid values.
             Example: jdbc/Appian.
        schema (str | Unset): DATABASE: schema name. CDM: auto-resolved if omitted. Example: public.
        description (str | Unset): A text description of the record type's purpose Example: Customer records.
        plural_name (str | Unset): The plural form of the record type name (auto-derived if not provided) Example:
            Customers.
        app_uuid (str | Unset): Application UUID (optional). When provided, the record type is added to the application
            and is given the same security role map. Example: app-uuid-123.
        fields (list[RecordTypeFieldDefinition] | Unset): Field definitions for the record type
        list_columns (list[str] | Unset): Field names to display as columns in the record list grid, in display order.
            References fieldName values from the fields parameter. If omitted, no list columns are configured.
             Example: ['customerName', 'status', 'amount'].
    """

    name: str
    source_type: CreateRecordTypeRequestSourceType
    create_table: bool | Unset = True
    table_name: str | Unset = UNSET
    record_id_column: str | Unset = UNSET
    field_mappings: list[SourceFieldMapping] | Unset = UNSET
    data_source_name: str | Unset = UNSET
    schema: str | Unset = UNSET
    description: str | Unset = UNSET
    plural_name: str | Unset = UNSET
    app_uuid: str | Unset = UNSET
    fields: list[RecordTypeFieldDefinition] | Unset = UNSET
    list_columns: list[str] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        source_type = self.source_type.value

        create_table = self.create_table

        table_name = self.table_name

        record_id_column = self.record_id_column

        field_mappings: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.field_mappings, Unset):
            field_mappings = []
            for field_mappings_item_data in self.field_mappings:
                field_mappings_item = field_mappings_item_data.to_dict()
                field_mappings.append(field_mappings_item)

        data_source_name = self.data_source_name

        schema = self.schema

        description = self.description

        plural_name = self.plural_name

        app_uuid = self.app_uuid

        fields: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.fields, Unset):
            fields = []
            for fields_item_data in self.fields:
                fields_item = fields_item_data.to_dict()
                fields.append(fields_item)

        list_columns: list[str] | Unset = UNSET
        if not isinstance(self.list_columns, Unset):
            list_columns = self.list_columns

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
                "sourceType": source_type,
            }
        )
        if create_table is not UNSET:
            field_dict["createTable"] = create_table
        if table_name is not UNSET:
            field_dict["tableName"] = table_name
        if record_id_column is not UNSET:
            field_dict["recordIdColumn"] = record_id_column
        if field_mappings is not UNSET:
            field_dict["fieldMappings"] = field_mappings
        if data_source_name is not UNSET:
            field_dict["dataSourceName"] = data_source_name
        if schema is not UNSET:
            field_dict["schema"] = schema
        if description is not UNSET:
            field_dict["description"] = description
        if plural_name is not UNSET:
            field_dict["pluralName"] = plural_name
        if app_uuid is not UNSET:
            field_dict["appUuid"] = app_uuid
        if fields is not UNSET:
            field_dict["fields"] = fields
        if list_columns is not UNSET:
            field_dict["listColumns"] = list_columns

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.record_type_field_definition import RecordTypeFieldDefinition  # noqa: PLC0415
        from ..models.source_field_mapping import SourceFieldMapping  # noqa: PLC0415

        d = dict(src_dict)
        name = d.pop("name")

        source_type = CreateRecordTypeRequestSourceType(d.pop("sourceType"))

        create_table = d.pop("createTable", UNSET)

        table_name = d.pop("tableName", UNSET)

        record_id_column = d.pop("recordIdColumn", UNSET)

        _field_mappings = d.pop("fieldMappings", UNSET)
        field_mappings: list[SourceFieldMapping] | Unset = UNSET
        if _field_mappings is not UNSET:
            field_mappings = []
            for field_mappings_item_data in _field_mappings:
                field_mappings_item = SourceFieldMapping.from_dict(field_mappings_item_data)

                field_mappings.append(field_mappings_item)

        data_source_name = d.pop("dataSourceName", UNSET)

        schema = d.pop("schema", UNSET)

        description = d.pop("description", UNSET)

        plural_name = d.pop("pluralName", UNSET)

        app_uuid = d.pop("appUuid", UNSET)

        _fields = d.pop("fields", UNSET)
        fields: list[RecordTypeFieldDefinition] | Unset = UNSET
        if _fields is not UNSET:
            fields = []
            for fields_item_data in _fields:
                fields_item = RecordTypeFieldDefinition.from_dict(fields_item_data)

                fields.append(fields_item)

        list_columns = cast(list[str], d.pop("listColumns", UNSET))

        create_record_type_request = cls(
            name=name,
            source_type=source_type,
            create_table=create_table,
            table_name=table_name,
            record_id_column=record_id_column,
            field_mappings=field_mappings,
            data_source_name=data_source_name,
            schema=schema,
            description=description,
            plural_name=plural_name,
            app_uuid=app_uuid,
            fields=fields,
            list_columns=list_columns,
        )

        return create_record_type_request
