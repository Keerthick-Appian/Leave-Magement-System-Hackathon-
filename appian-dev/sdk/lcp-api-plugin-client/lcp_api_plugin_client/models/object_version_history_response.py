from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.object_version_history_item import ObjectVersionHistoryItem


T = TypeVar("T", bound="ObjectVersionHistoryResponse")


@_attrs_define
class ObjectVersionHistoryResponse:
    """Version-comparison tokens for the requested UUIDs. Always accompanies a `200`, even when some items failed — check
    `errors`.

        Attributes:
            items (list[ObjectVersionHistoryItem]): One item per *distinct* requested UUID, in request order. Match items to
                requests by `uuid`, never by index.
            total (int): Number of entries in `items`. Smaller than the number of UUIDs sent if the request contained
                duplicates or blank entries.
                 Example: 2.
            errors (int): How many items failed. Zero when every object was readable. Example: 0.
    """

    items: list[ObjectVersionHistoryItem]
    total: int
    errors: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        items = []
        for items_item_data in self.items:
            items_item = items_item_data.to_dict()
            items.append(items_item)

        total = self.total

        errors = self.errors

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "items": items,
                "total": total,
                "errors": errors,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.object_version_history_item import ObjectVersionHistoryItem  # noqa: PLC0415

        d = dict(src_dict)
        items = []
        _items = d.pop("items")
        for items_item_data in _items:
            items_item = ObjectVersionHistoryItem.from_dict(items_item_data)

            items.append(items_item)

        total = d.pop("total")

        errors = d.pop("errors")

        object_version_history_response = cls(
            items=items,
            total=total,
            errors=errors,
        )

        object_version_history_response.additional_properties = d
        return object_version_history_response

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
