from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.design_object_search_result import DesignObjectSearchResult


T = TypeVar("T", bound="DesignObjectSearchResults")


@_attrs_define
class DesignObjectSearchResults:
    """
    Attributes:
        items (list[DesignObjectSearchResult]):
        total (int): Total number of results matching the query. May be greater than the size of items when offset and
            limit are applied.
        offset (int | Unset): Zero-based index of the first result in this page.
        limit (int | Unset): Maximum number of results requested per page.
    """

    items: list[DesignObjectSearchResult]
    total: int
    offset: int | Unset = UNSET
    limit: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        items = []
        for items_item_data in self.items:
            items_item = items_item_data.to_dict()
            items.append(items_item)

        total = self.total

        offset = self.offset

        limit = self.limit

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "items": items,
                "total": total,
            }
        )
        if offset is not UNSET:
            field_dict["offset"] = offset
        if limit is not UNSET:
            field_dict["limit"] = limit

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.design_object_search_result import DesignObjectSearchResult  # noqa: PLC0415

        d = dict(src_dict)
        items = []
        _items = d.pop("items")
        for items_item_data in _items:
            items_item = DesignObjectSearchResult.from_dict(items_item_data)

            items.append(items_item)

        total = d.pop("total")

        offset = d.pop("offset", UNSET)

        limit = d.pop("limit", UNSET)

        design_object_search_results = cls(
            items=items,
            total=total,
            offset=offset,
            limit=limit,
        )

        design_object_search_results.additional_properties = d
        return design_object_search_results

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
