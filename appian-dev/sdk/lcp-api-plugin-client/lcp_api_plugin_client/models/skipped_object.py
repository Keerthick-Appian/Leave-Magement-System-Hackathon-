from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SkippedObject")


@_attrs_define
class SkippedObject:
    """Something the API could not record, on a call that otherwise succeeded.

    The objects are already written by the time completion runs, so bookkeeping trouble is reported rather than raised:
    an entry here costs that object its package row and nothing more. A `uuid` and `type` of null describe a whole-call
    problem (the log document could not be written, or the package could not be filled) rather than one object.

        Attributes:
            reason (str): What could not be recorded, and why Example: Unrecognised object type, so the package row would
                have no type to file it under.
            uuid (None | str | Unset): UUID of the object, as the caller reported it; null for a whole-call problem Example:
                6c1d4e5f-7081-92a3-b4c5-d6e7f8091a2b.
            type_ (None | str | Unset): Object type, as the caller reported it; null for a whole-call problem Example:
                KNOWLEDGE_CENTRE.
    """

    reason: str
    uuid: None | str | Unset = UNSET
    type_: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        reason = self.reason

        uuid: None | str | Unset
        if isinstance(self.uuid, Unset):
            uuid = UNSET
        else:
            uuid = self.uuid

        type_: None | str | Unset
        if isinstance(self.type_, Unset):
            type_ = UNSET
        else:
            type_ = self.type_

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "reason": reason,
            }
        )
        if uuid is not UNSET:
            field_dict["uuid"] = uuid
        if type_ is not UNSET:
            field_dict["type"] = type_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        reason = d.pop("reason")

        def _parse_uuid(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        uuid = _parse_uuid(d.pop("uuid", UNSET))

        def _parse_type_(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        type_ = _parse_type_(d.pop("type", UNSET))

        skipped_object = cls(
            reason=reason,
            uuid=uuid,
            type_=type_,
        )

        skipped_object.additional_properties = d
        return skipped_object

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
