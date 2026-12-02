from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.executed_ddl import ExecutedDdl


T = TypeVar("T", bound="DeleteRecordTypeFieldResponse200")


@_attrs_define
class DeleteRecordTypeFieldResponse200:
    """
    Attributes:
        field_ddl (list[ExecutedDdl] | Unset):
    """

    field_ddl: list[ExecutedDdl] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        field_ddl: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.field_ddl, Unset):
            field_ddl = []
            for field_ddl_item_data in self.field_ddl:
                field_ddl_item = field_ddl_item_data.to_dict()
                field_ddl.append(field_ddl_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if field_ddl is not UNSET:
            field_dict["_ddl"] = field_ddl

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.executed_ddl import ExecutedDdl  # noqa: PLC0415

        d = dict(src_dict)
        _field_ddl = d.pop("_ddl", UNSET)
        field_ddl: list[ExecutedDdl] | Unset = UNSET
        if _field_ddl is not UNSET:
            field_ddl = []
            for field_ddl_item_data in _field_ddl:
                field_ddl_item = ExecutedDdl.from_dict(field_ddl_item_data)

                field_ddl.append(field_ddl_item)

        delete_record_type_field_response_200 = cls(
            field_ddl=field_ddl,
        )

        delete_record_type_field_response_200.additional_properties = d
        return delete_record_type_field_response_200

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
