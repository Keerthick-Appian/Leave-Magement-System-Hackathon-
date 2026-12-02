from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="RecordTypeSearchField")


@_attrs_define
class RecordTypeSearchField:
    """One field a record type's search box matches on.

    Appian stores this as a single string — the relationship UUIDs traversed to reach the field, then the field's own
    UUID, joined with `/`. It is split here into the two parts a record security condition already reports, so a caller
    resolving a searched field uses one vocabulary for both.

        Attributes:
            field_uuid (str | Unset): The searched field's UUID. On this record type unless `relationshipPath` says
                otherwise.
                 Example: b0258b24-66b4-490a-885e-cc88d19fd872.
            relationship_path (list[str] | Unset): The relationship UUIDs traversed to reach the field, in order. Absent for
                a field on this record type.
                 Example: ['04db9a39-bb96-4339-ad54-36eb40c38475'].
            order (int | Unset): The configured position of this field in the search, 1-based. Example: 1.
    """

    field_uuid: str | Unset = UNSET
    relationship_path: list[str] | Unset = UNSET
    order: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        field_uuid = self.field_uuid

        relationship_path: list[str] | Unset = UNSET
        if not isinstance(self.relationship_path, Unset):
            relationship_path = self.relationship_path

        order = self.order

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if field_uuid is not UNSET:
            field_dict["fieldUuid"] = field_uuid
        if relationship_path is not UNSET:
            field_dict["relationshipPath"] = relationship_path
        if order is not UNSET:
            field_dict["order"] = order

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        field_uuid = d.pop("fieldUuid", UNSET)

        relationship_path = cast(list[str], d.pop("relationshipPath", UNSET))

        order = d.pop("order", UNSET)

        record_type_search_field = cls(
            field_uuid=field_uuid,
            relationship_path=relationship_path,
            order=order,
        )

        record_type_search_field.additional_properties = d
        return record_type_search_field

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
