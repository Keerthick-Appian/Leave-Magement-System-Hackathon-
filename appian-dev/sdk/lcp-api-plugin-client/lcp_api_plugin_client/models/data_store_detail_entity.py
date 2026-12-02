from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="DataStoreDetailEntity")


@_attrs_define
class DataStoreDetailEntity:
    """One entity: a mapping from a custom data type onto a table in the store's data source.

    Attributes:
        uuid (None | str | Unset): The entity's identity, minted by the platform. It cannot be supplied on a create or
            an update — an update matches entities by *type* instead — and is reported so a caller can tell a preserved
            mapping from a recreated one.
        name (str | Unset): The entity name, which is what an expression uses to address the mapping. Defaults to the
            custom data type's name.
        type_id (int | None | Unset): The numeric type id as stored. A per-version pointer; do not persist it or pass it
            back.
        type_reference (None | str | Unset): The qualified name of the custom data type this entity maps, e.g.
            "{urn:com:appian:types:MyApp}OrderItem". Null when the stored type id names no live type — a real state, not a
            read failure: a store keeps pointing at a type id after the type is deleted, and that broken mapping is worth
            seeing.
             Example: {urn:com:appian:types:MyApp}OrderItem.
    """

    uuid: None | str | Unset = UNSET
    name: str | Unset = UNSET
    type_id: int | None | Unset = UNSET
    type_reference: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        uuid: None | str | Unset
        if isinstance(self.uuid, Unset):
            uuid = UNSET
        else:
            uuid = self.uuid

        name = self.name

        type_id: int | None | Unset
        if isinstance(self.type_id, Unset):
            type_id = UNSET
        else:
            type_id = self.type_id

        type_reference: None | str | Unset
        if isinstance(self.type_reference, Unset):
            type_reference = UNSET
        else:
            type_reference = self.type_reference

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if uuid is not UNSET:
            field_dict["uuid"] = uuid
        if name is not UNSET:
            field_dict["name"] = name
        if type_id is not UNSET:
            field_dict["typeId"] = type_id
        if type_reference is not UNSET:
            field_dict["typeReference"] = type_reference

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_uuid(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        uuid = _parse_uuid(d.pop("uuid", UNSET))

        name = d.pop("name", UNSET)

        def _parse_type_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        type_id = _parse_type_id(d.pop("typeId", UNSET))

        def _parse_type_reference(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        type_reference = _parse_type_reference(d.pop("typeReference", UNSET))

        data_store_detail_entity = cls(
            uuid=uuid,
            name=name,
            type_id=type_id,
            type_reference=type_reference,
        )

        data_store_detail_entity.additional_properties = d
        return data_store_detail_entity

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
