from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="DeleteCustomRecordFieldRequest")


@_attrs_define
class DeleteCustomRecordFieldRequest:
    """Optional request body for deleting a custom field from a record type.

    Exists only to carry a versionId. Custom fields are not backed by storage, so there is no table-update decision to
    make (contrast DeleteRecordTypeFieldRequest).

        Attributes:
            version_id (str | Unset): Current version ID for optimistic concurrency control. Read it from the record type
                (GET /record-types/{uuid}) and pass it back to be sure nobody else changed the record type in between; a stale
                token is refused with 409 and the field is left in place. Optional — an omitted or blank value, or an omitted
                body altogether, skips the check and deletes unguarded. Example: 7.
    """

    version_id: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        version_id = self.version_id

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if version_id is not UNSET:
            field_dict["versionId"] = version_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        version_id = d.pop("versionId", UNSET)

        delete_custom_record_field_request = cls(
            version_id=version_id,
        )

        return delete_custom_record_field_request
