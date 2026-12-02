from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.executed_ddl_operation import ExecutedDdlOperation
from ..models.executed_ddl_outcome import ExecutedDdlOutcome
from ..types import UNSET, Unset

T = TypeVar("T", bound="ExecutedDdl")


@_attrs_define
class ExecutedDdl:
    """One SQL script a record-type write ran on its data source, answered beside the write under `_ddl` (a list:
    configuring record events creates four tables in one call). Present on POST /record-types with createTable, POST
    /record-types/{uuid}/fields and DELETE /record-types/{uuid}/fields/{fieldUuid} for a codeless (CDM) record type, on
    success and on any failure after the script ran. `statements` are the platform's own: the generated script split by
    the data source's dialect exactly as the platform's SQL executor split it to run it, in that database's SQL. A write
    that changed no table carries no `_ddl`.

        Attributes:
            operation (ExecutedDdlOperation):
            outcome (ExecutedDdlOutcome): `ran`: the platform executed the script. `failed`: the platform reported the
                script failed on a database whose DDL is not transactional (MySQL, MariaDB, Oracle), so the statements before
                the failing one may have been applied; compare the table. A failure on a database with transactional DDL is
                rolled back and not reported.
            record_type (str): Name of the record type the script was for.
            data_source (str):  Example: jdbc/Appian.
            table (str):
            field (str | Unset): The field whose column was added or dropped; absent for createTable.
            database_type (str | Unset): The data source's database type as the platform identifies it. Example: MARIADB.
            schema (str | Unset):
            transactional_ddl (bool | Unset): Whether the database rolls a failed DDL script back whole.
            statements (list[str] | Unset):  Example: ['ALTER TABLE `ddl_rt` ADD `ddl_notes` VARCHAR(100)'].
            unreadable (str | Unset): Present instead of `statements` when the script ran but its text could not be read
                back; says why and which document in the CDM DDL folder holds it.
    """

    operation: ExecutedDdlOperation
    outcome: ExecutedDdlOutcome
    record_type: str
    data_source: str
    table: str
    field: str | Unset = UNSET
    database_type: str | Unset = UNSET
    schema: str | Unset = UNSET
    transactional_ddl: bool | Unset = UNSET
    statements: list[str] | Unset = UNSET
    unreadable: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        operation = self.operation.value

        outcome = self.outcome.value

        record_type = self.record_type

        data_source = self.data_source

        table = self.table

        field = self.field

        database_type = self.database_type

        schema = self.schema

        transactional_ddl = self.transactional_ddl

        statements: list[str] | Unset = UNSET
        if not isinstance(self.statements, Unset):
            statements = self.statements

        unreadable = self.unreadable

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "operation": operation,
                "outcome": outcome,
                "recordType": record_type,
                "dataSource": data_source,
                "table": table,
            }
        )
        if field is not UNSET:
            field_dict["field"] = field
        if database_type is not UNSET:
            field_dict["databaseType"] = database_type
        if schema is not UNSET:
            field_dict["schema"] = schema
        if transactional_ddl is not UNSET:
            field_dict["transactionalDdl"] = transactional_ddl
        if statements is not UNSET:
            field_dict["statements"] = statements
        if unreadable is not UNSET:
            field_dict["unreadable"] = unreadable

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        operation = ExecutedDdlOperation(d.pop("operation"))

        outcome = ExecutedDdlOutcome(d.pop("outcome"))

        record_type = d.pop("recordType")

        data_source = d.pop("dataSource")

        table = d.pop("table")

        field = d.pop("field", UNSET)

        database_type = d.pop("databaseType", UNSET)

        schema = d.pop("schema", UNSET)

        transactional_ddl = d.pop("transactionalDdl", UNSET)

        statements = cast(list[str], d.pop("statements", UNSET))

        unreadable = d.pop("unreadable", UNSET)

        executed_ddl = cls(
            operation=operation,
            outcome=outcome,
            record_type=record_type,
            data_source=data_source,
            table=table,
            field=field,
            database_type=database_type,
            schema=schema,
            transactional_ddl=transactional_ddl,
            statements=statements,
            unreadable=unreadable,
        )

        executed_ddl.additional_properties = d
        return executed_ddl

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
