from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.process_mining_event_attributes_item import ProcessMiningEventAttributesItem


T = TypeVar("T", bound="ProcessMiningEvent")


@_attrs_define
class ProcessMiningEvent:
    """
    Attributes:
        name (str | Unset):
        start (datetime.datetime | Unset): Event start time in UTC
        end (datetime.datetime | Unset): Event end time in UTC
        duration_ms (int | Unset):
        attributes (list[ProcessMiningEventAttributesItem] | Unset):
    """

    name: str | Unset = UNSET
    start: datetime.datetime | Unset = UNSET
    end: datetime.datetime | Unset = UNSET
    duration_ms: int | Unset = UNSET
    attributes: list[ProcessMiningEventAttributesItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        start: str | Unset = UNSET
        if not isinstance(self.start, Unset):
            start = self.start.isoformat()

        end: str | Unset = UNSET
        if not isinstance(self.end, Unset):
            end = self.end.isoformat()

        duration_ms = self.duration_ms

        attributes: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.attributes, Unset):
            attributes = []
            for attributes_item_data in self.attributes:
                attributes_item = attributes_item_data.to_dict()
                attributes.append(attributes_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if start is not UNSET:
            field_dict["start"] = start
        if end is not UNSET:
            field_dict["end"] = end
        if duration_ms is not UNSET:
            field_dict["durationMs"] = duration_ms
        if attributes is not UNSET:
            field_dict["attributes"] = attributes

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.process_mining_event_attributes_item import ProcessMiningEventAttributesItem  # noqa: PLC0415

        d = dict(src_dict)
        name = d.pop("name", UNSET)

        _start = d.pop("start", UNSET)
        start: datetime.datetime | Unset
        if isinstance(_start, Unset):
            start = UNSET
        else:
            start = datetime.datetime.fromisoformat(_start)

        _end = d.pop("end", UNSET)
        end: datetime.datetime | Unset
        if isinstance(_end, Unset):
            end = UNSET
        else:
            end = datetime.datetime.fromisoformat(_end)

        duration_ms = d.pop("durationMs", UNSET)

        _attributes = d.pop("attributes", UNSET)
        attributes: list[ProcessMiningEventAttributesItem] | Unset = UNSET
        if _attributes is not UNSET:
            attributes = []
            for attributes_item_data in _attributes:
                attributes_item = ProcessMiningEventAttributesItem.from_dict(attributes_item_data)

                attributes.append(attributes_item)

        process_mining_event = cls(
            name=name,
            start=start,
            end=end,
            duration_ms=duration_ms,
            attributes=attributes,
        )

        process_mining_event.additional_properties = d
        return process_mining_event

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
