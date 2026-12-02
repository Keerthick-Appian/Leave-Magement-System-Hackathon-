from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="ObjectBatchItemObject")


@_attrs_define
class ObjectBatchItemObject:
    """The object's full definition when `status` is `ok`, otherwise absent. The shape depends on `objectType` and is
    identical to the body of the corresponding single-object `GET` (`ExpressionRule`, `Interface`, `Constant`,
    `Document`, `Folder`, `IntegrationDetail`, `ConnectedSystemDetail`, `ProcessModel`, `RecordType`, `Site`, `WebApi`,
    `Group`, `DataType`) — with the exception that designer URLs are omitted. Left as a free-form object rather than a
    `oneOf` so that a client can store or forward a definition of a type it does not model.

    """

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        object_batch_item_object = cls()

        object_batch_item_object.additional_properties = d
        return object_batch_item_object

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
