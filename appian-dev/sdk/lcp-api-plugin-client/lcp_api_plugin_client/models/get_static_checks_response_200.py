from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.get_static_checks_response_200_batch import GetStaticChecksResponse200Batch
    from ..models.get_static_checks_response_200_items_item import GetStaticChecksResponse200ItemsItem
    from ..models.get_static_checks_response_200_page_objects_item import GetStaticChecksResponse200PageObjectsItem


T = TypeVar("T", bound="GetStaticChecksResponse200")


@_attrs_define
class GetStaticChecksResponse200:
    """
    Attributes:
        object_ (None | str | Unset): The resolved objectUuid for a single-object scan; null otherwise
        items (list[GetStaticChecksResponse200ItemsItem] | Unset): Objects that have static-check findings
        page_objects (list[GetStaticChecksResponse200PageObjectsItem] | Unset): The objects scanned on this page
            (app/package scope), in the stable server-side order. Defines the canonical page for all tiers.
        batch (GetStaticChecksResponse200Batch | Unset): Pagination cursor for app and package scans
        total_objects_scanned (int | Unset): Present for app and package scans
        field_warnings (list[str] | Unset): Warnings about failed sources or skipped scopes
    """

    object_: None | str | Unset = UNSET
    items: list[GetStaticChecksResponse200ItemsItem] | Unset = UNSET
    page_objects: list[GetStaticChecksResponse200PageObjectsItem] | Unset = UNSET
    batch: GetStaticChecksResponse200Batch | Unset = UNSET
    total_objects_scanned: int | Unset = UNSET
    field_warnings: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_: None | str | Unset
        if isinstance(self.object_, Unset):
            object_ = UNSET
        else:
            object_ = self.object_

        items: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.items, Unset):
            items = []
            for items_item_data in self.items:
                items_item = items_item_data.to_dict()
                items.append(items_item)

        page_objects: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.page_objects, Unset):
            page_objects = []
            for page_objects_item_data in self.page_objects:
                page_objects_item = page_objects_item_data.to_dict()
                page_objects.append(page_objects_item)

        batch: dict[str, Any] | Unset = UNSET
        if not isinstance(self.batch, Unset):
            batch = self.batch.to_dict()

        total_objects_scanned = self.total_objects_scanned

        field_warnings: list[str] | Unset = UNSET
        if not isinstance(self.field_warnings, Unset):
            field_warnings = self.field_warnings

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if object_ is not UNSET:
            field_dict["object"] = object_
        if items is not UNSET:
            field_dict["items"] = items
        if page_objects is not UNSET:
            field_dict["pageObjects"] = page_objects
        if batch is not UNSET:
            field_dict["batch"] = batch
        if total_objects_scanned is not UNSET:
            field_dict["totalObjectsScanned"] = total_objects_scanned
        if field_warnings is not UNSET:
            field_dict["_warnings"] = field_warnings

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_static_checks_response_200_batch import GetStaticChecksResponse200Batch  # noqa: PLC0415
        from ..models.get_static_checks_response_200_items_item import GetStaticChecksResponse200ItemsItem  # noqa: PLC0415
        from ..models.get_static_checks_response_200_page_objects_item import GetStaticChecksResponse200PageObjectsItem  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_object_(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        object_ = _parse_object_(d.pop("object", UNSET))

        _items = d.pop("items", UNSET)
        items: list[GetStaticChecksResponse200ItemsItem] | Unset = UNSET
        if _items is not UNSET:
            items = []
            for items_item_data in _items:
                items_item = GetStaticChecksResponse200ItemsItem.from_dict(items_item_data)

                items.append(items_item)

        _page_objects = d.pop("pageObjects", UNSET)
        page_objects: list[GetStaticChecksResponse200PageObjectsItem] | Unset = UNSET
        if _page_objects is not UNSET:
            page_objects = []
            for page_objects_item_data in _page_objects:
                page_objects_item = GetStaticChecksResponse200PageObjectsItem.from_dict(page_objects_item_data)

                page_objects.append(page_objects_item)

        _batch = d.pop("batch", UNSET)
        batch: GetStaticChecksResponse200Batch | Unset
        if isinstance(_batch, Unset):
            batch = UNSET
        else:
            batch = GetStaticChecksResponse200Batch.from_dict(_batch)

        total_objects_scanned = d.pop("totalObjectsScanned", UNSET)

        field_warnings = cast(list[str], d.pop("_warnings", UNSET))

        get_static_checks_response_200 = cls(
            object_=object_,
            items=items,
            page_objects=page_objects,
            batch=batch,
            total_objects_scanned=total_objects_scanned,
            field_warnings=field_warnings,
        )

        get_static_checks_response_200.additional_properties = d
        return get_static_checks_response_200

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
