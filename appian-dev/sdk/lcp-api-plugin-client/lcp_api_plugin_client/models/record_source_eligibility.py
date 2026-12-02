from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="RecordSourceEligibility")


@_attrs_define
class RecordSourceEligibility:
    """The same verdict the write paths reach, so it can be checked before writing.

    Attributes:
        can_back_record_type (bool | Unset): False only for a composite primary key. Example: True.
        record_id_column_required (bool | Unset): True when the table has no primary key, so the caller must name a
            `recordIdColumn`. Example: False.
        record_id_column (str | Unset): The column the write paths would use as the record id, when the table names one
            itself. Example: id.
        reason (str | Unset): Why the table cannot back a record type, or why a `recordIdColumn` is needed. Absent when
            there is nothing to explain. Example: The table has a composite primary key (order_id, line_no). A record type
            needs exactly one column to identify a row, so this table cannot back one through this API. Use a view or table
            with a single-column primary key..
    """

    can_back_record_type: bool | Unset = UNSET
    record_id_column_required: bool | Unset = UNSET
    record_id_column: str | Unset = UNSET
    reason: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        can_back_record_type = self.can_back_record_type

        record_id_column_required = self.record_id_column_required

        record_id_column = self.record_id_column

        reason = self.reason

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if can_back_record_type is not UNSET:
            field_dict["canBackRecordType"] = can_back_record_type
        if record_id_column_required is not UNSET:
            field_dict["recordIdColumnRequired"] = record_id_column_required
        if record_id_column is not UNSET:
            field_dict["recordIdColumn"] = record_id_column
        if reason is not UNSET:
            field_dict["reason"] = reason

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        can_back_record_type = d.pop("canBackRecordType", UNSET)

        record_id_column_required = d.pop("recordIdColumnRequired", UNSET)

        record_id_column = d.pop("recordIdColumn", UNSET)

        reason = d.pop("reason", UNSET)

        record_source_eligibility = cls(
            can_back_record_type=can_back_record_type,
            record_id_column_required=record_id_column_required,
            record_id_column=record_id_column,
            reason=reason,
        )

        record_source_eligibility.additional_properties = d
        return record_source_eligibility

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
