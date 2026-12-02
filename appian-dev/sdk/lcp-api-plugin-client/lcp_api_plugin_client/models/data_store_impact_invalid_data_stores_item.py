from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="DataStoreImpactInvalidDataStoresItem")


@_attrs_define
class DataStoreImpactInvalidDataStoresItem:
    """
    Attributes:
        uuid (str | Unset): UUID of the data store.
        name (str | Unset): Name of the data store.
        will_auto_update (bool | Unset): Whether Appian will repair this data store's schema itself on its next publish.
            False is the one that needs a person: the data store stays broken until someone acts on it.
        messages (list[str] | Unset): The platform's own validation messages for this data store.
    """

    uuid: str | Unset = UNSET
    name: str | Unset = UNSET
    will_auto_update: bool | Unset = UNSET
    messages: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        uuid = self.uuid

        name = self.name

        will_auto_update = self.will_auto_update

        messages: list[str] | Unset = UNSET
        if not isinstance(self.messages, Unset):
            messages = self.messages

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if uuid is not UNSET:
            field_dict["uuid"] = uuid
        if name is not UNSET:
            field_dict["name"] = name
        if will_auto_update is not UNSET:
            field_dict["willAutoUpdate"] = will_auto_update
        if messages is not UNSET:
            field_dict["messages"] = messages

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        uuid = d.pop("uuid", UNSET)

        name = d.pop("name", UNSET)

        will_auto_update = d.pop("willAutoUpdate", UNSET)

        messages = cast(list[str], d.pop("messages", UNSET))

        data_store_impact_invalid_data_stores_item = cls(
            uuid=uuid,
            name=name,
            will_auto_update=will_auto_update,
            messages=messages,
        )

        data_store_impact_invalid_data_stores_item.additional_properties = d
        return data_store_impact_invalid_data_stores_item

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
