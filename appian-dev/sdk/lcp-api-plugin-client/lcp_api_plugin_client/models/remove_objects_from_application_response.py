from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.remove_objects_from_application_response_messages_item import (
        RemoveObjectsFromApplicationResponseMessagesItem,
    )


T = TypeVar("T", bound="RemoveObjectsFromApplicationResponse")


@_attrs_define
class RemoveObjectsFromApplicationResponse:
    """
    Attributes:
        success (bool): True when nothing failed (failed == 0). A skip is not a failure.
        removed (int): How many requested entries were members of the application and were successfully unassociated.
        skipped (int): How many requested entries required no action — a duplicate of an earlier entry in the request,
            or an object that was not associated with the application.
        failed (int): How many requested entries could not be processed — unresolvable references, or objects whose
            removal errored. Each has an entry in messages.
        message (str): Human-readable summary, e.g. "Removed 3, skipped 2, failed 2". removed + skipped + failed equals
            the number of entries in the request (duplicates included).
        messages (list[RemoveObjectsFromApplicationResponseMessagesItem] | Unset): One entry per requested UUID that was
            skipped or failed (removed entries are omitted). Present only when there is at least one such entry.
    """

    success: bool
    removed: int
    skipped: int
    failed: int
    message: str
    messages: list[RemoveObjectsFromApplicationResponseMessagesItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        success = self.success

        removed = self.removed

        skipped = self.skipped

        failed = self.failed

        message = self.message

        messages: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.messages, Unset):
            messages = []
            for messages_item_data in self.messages:
                messages_item = messages_item_data.to_dict()
                messages.append(messages_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "success": success,
                "removed": removed,
                "skipped": skipped,
                "failed": failed,
                "message": message,
            }
        )
        if messages is not UNSET:
            field_dict["messages"] = messages

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.remove_objects_from_application_response_messages_item import (
            RemoveObjectsFromApplicationResponseMessagesItem,  # noqa: PLC0415
        )

        d = dict(src_dict)
        success = d.pop("success")

        removed = d.pop("removed")

        skipped = d.pop("skipped")

        failed = d.pop("failed")

        message = d.pop("message")

        _messages = d.pop("messages", UNSET)
        messages: list[RemoveObjectsFromApplicationResponseMessagesItem] | Unset = UNSET
        if _messages is not UNSET:
            messages = []
            for messages_item_data in _messages:
                messages_item = RemoveObjectsFromApplicationResponseMessagesItem.from_dict(messages_item_data)

                messages.append(messages_item)

        remove_objects_from_application_response = cls(
            success=success,
            removed=removed,
            skipped=skipped,
            failed=failed,
            message=message,
            messages=messages,
        )

        remove_objects_from_application_response.additional_properties = d
        return remove_objects_from_application_response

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
