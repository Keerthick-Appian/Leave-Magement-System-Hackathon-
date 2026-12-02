from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.remove_objects_from_application_response_messages_item_outcome import (
    RemoveObjectsFromApplicationResponseMessagesItemOutcome,
)

T = TypeVar("T", bound="RemoveObjectsFromApplicationResponseMessagesItem")


@_attrs_define
class RemoveObjectsFromApplicationResponseMessagesItem:
    """
    Attributes:
        uuid (str): The requested UUID (or qualified name) this entry is about.
        outcome (RemoveObjectsFromApplicationResponseMessagesItemOutcome): Which bucket this entry fell into.
        reason (str): Human-readable explanation of the outcome.
    """

    uuid: str
    outcome: RemoveObjectsFromApplicationResponseMessagesItemOutcome
    reason: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        uuid = self.uuid

        outcome = self.outcome.value

        reason = self.reason

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "uuid": uuid,
                "outcome": outcome,
                "reason": reason,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        uuid = d.pop("uuid")

        outcome = RemoveObjectsFromApplicationResponseMessagesItemOutcome(d.pop("outcome"))

        reason = d.pop("reason")

        remove_objects_from_application_response_messages_item = cls(
            uuid=uuid,
            outcome=outcome,
            reason=reason,
        )

        remove_objects_from_application_response_messages_item.additional_properties = d
        return remove_objects_from_application_response_messages_item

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
