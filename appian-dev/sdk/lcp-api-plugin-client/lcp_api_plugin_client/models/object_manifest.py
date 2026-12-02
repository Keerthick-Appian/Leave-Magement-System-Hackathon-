from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.object_manifest_entry import ObjectManifestEntry


T = TypeVar("T", bound="ObjectManifest")


@_attrs_define
class ObjectManifest:
    """The complete list of objects in an application, with a change token for each. See `GET
    /applications/{appUuid}/manifest`.

        Attributes:
            items (list[ObjectManifestEntry]): One entry per visible object, sorted by (objectType, uuid).
            total (int): Number of entries in `items`. The exact denominator for a progress display. Example: 275.
            truncated (bool): Always `false` today. It exists so that a client can detect a future capped response rather
                than mistaking a partial manifest for a complete one — a distinction that matters because a client diffing
                against a baseline would otherwise treat the missing objects as deleted.
                 Example: False.
    """

    items: list[ObjectManifestEntry]
    total: int
    truncated: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        items = []
        for items_item_data in self.items:
            items_item = items_item_data.to_dict()
            items.append(items_item)

        total = self.total

        truncated = self.truncated

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "items": items,
                "total": total,
                "truncated": truncated,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.object_manifest_entry import ObjectManifestEntry  # noqa: PLC0415

        d = dict(src_dict)
        items = []
        _items = d.pop("items")
        for items_item_data in _items:
            items_item = ObjectManifestEntry.from_dict(items_item_data)

            items.append(items_item)

        total = d.pop("total")

        truncated = d.pop("truncated")

        object_manifest = cls(
            items=items,
            total=total,
            truncated=truncated,
        )

        object_manifest.additional_properties = d
        return object_manifest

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
