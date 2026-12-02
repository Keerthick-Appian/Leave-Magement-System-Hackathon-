from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.process_mining_events_in_case_response_items_inner import ProcessMiningEventsInCaseResponseItemsInner


T = TypeVar("T", bound="ProcessMiningEventsInCaseResponse")


@_attrs_define
class ProcessMiningEventsInCaseResponse:
    """
    Attributes:
        items (list[ProcessMiningEventsInCaseResponseItemsInner]):
        total (int):
        total_events (int | Unset):
        limit (int | Unset):
        offset (int | Unset):
    """

    items: list[ProcessMiningEventsInCaseResponseItemsInner]
    total: int
    total_events: int | Unset = UNSET
    limit: int | Unset = UNSET
    offset: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        items = []
        for items_item_data in self.items:
            items_item = items_item_data.to_dict()
            items.append(items_item)

        total = self.total

        total_events = self.total_events

        limit = self.limit

        offset = self.offset

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "items": items,
                "total": total,
            }
        )
        if total_events is not UNSET:
            field_dict["totalEvents"] = total_events
        if limit is not UNSET:
            field_dict["limit"] = limit
        if offset is not UNSET:
            field_dict["offset"] = offset

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.process_mining_events_in_case_response_items_inner import (
            ProcessMiningEventsInCaseResponseItemsInner,  # noqa: PLC0415
        )

        d = dict(src_dict)
        items = []
        _items = d.pop("items")
        for items_item_data in _items:
            items_item = ProcessMiningEventsInCaseResponseItemsInner.from_dict(items_item_data)

            items.append(items_item)

        total = d.pop("total")

        total_events = d.pop("totalEvents", UNSET)

        limit = d.pop("limit", UNSET)

        offset = d.pop("offset", UNSET)

        process_mining_events_in_case_response = cls(
            items=items,
            total=total,
            total_events=total_events,
            limit=limit,
            offset=offset,
        )

        process_mining_events_in_case_response.additional_properties = d
        return process_mining_events_in_case_response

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
