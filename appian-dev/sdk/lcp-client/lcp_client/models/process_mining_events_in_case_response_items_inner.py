from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.process_mining_event import ProcessMiningEvent


T = TypeVar("T", bound="ProcessMiningEventsInCaseResponseItemsInner")


@_attrs_define
class ProcessMiningEventsInCaseResponseItemsInner:
    """
    Attributes:
        case_id (int | Unset):
        events (list[ProcessMiningEvent] | Unset):
    """

    case_id: int | Unset = UNSET
    events: list[ProcessMiningEvent] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        case_id = self.case_id

        events: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.events, Unset):
            events = []
            for events_item_data in self.events:
                events_item = events_item_data.to_dict()
                events.append(events_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if case_id is not UNSET:
            field_dict["caseId"] = case_id
        if events is not UNSET:
            field_dict["events"] = events

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.process_mining_event import ProcessMiningEvent  # noqa: PLC0415

        d = dict(src_dict)
        case_id = d.pop("caseId", UNSET)

        _events = d.pop("events", UNSET)
        events: list[ProcessMiningEvent] | Unset = UNSET
        if _events is not UNSET:
            events = []
            for events_item_data in _events:
                events_item = ProcessMiningEvent.from_dict(events_item_data)

                events.append(events_item)

        process_mining_events_in_case_response_items_inner = cls(
            case_id=case_id,
            events=events,
        )

        process_mining_events_in_case_response_items_inner.additional_properties = d
        return process_mining_events_in_case_response_items_inner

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
