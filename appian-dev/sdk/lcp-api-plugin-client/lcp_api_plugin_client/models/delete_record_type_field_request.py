from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="DeleteRecordTypeFieldRequest")


@_attrs_define
class DeleteRecordTypeFieldRequest:
    """Request body for deleting a field from a record type.

    Attributes:
        update_table (bool | Unset): When true, Appian ALTERs the database table to drop the column (mirrors the 'Update
            Table' checkbox in Appian Designer). When false, returns an error — non-CDM operations are not yet supported.
            Default: True. Example: True.
    """

    update_table: bool | Unset = True

    def to_dict(self) -> dict[str, Any]:
        update_table = self.update_table

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if update_table is not UNSET:
            field_dict["updateTable"] = update_table

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        update_table = d.pop("updateTable", UNSET)

        delete_record_type_field_request = cls(
            update_table=update_table,
        )

        return delete_record_type_field_request
