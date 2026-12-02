from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ProcessMiningEventTimespanFilter")


@_attrs_define
class ProcessMiningEventTimespanFilter:
    """
    Attributes:
        type_ (str):
        from_ (datetime.datetime): Start of range (ISO 8601)
        to (datetime.datetime): End of range (ISO 8601)
        start_in_range (bool | Unset):  Default: False.
        end_in_range (bool | Unset):  Default: False.
        inverted (bool | Unset):  Default: False.
    """

    type_: str
    from_: datetime.datetime
    to: datetime.datetime
    start_in_range: bool | Unset = False
    end_in_range: bool | Unset = False
    inverted: bool | Unset = False
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_

        from_ = self.from_.isoformat()

        to = self.to.isoformat()

        start_in_range = self.start_in_range

        end_in_range = self.end_in_range

        inverted = self.inverted

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
                "from": from_,
                "to": to,
            }
        )
        if start_in_range is not UNSET:
            field_dict["startInRange"] = start_in_range
        if end_in_range is not UNSET:
            field_dict["endInRange"] = end_in_range
        if inverted is not UNSET:
            field_dict["inverted"] = inverted

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_ = d.pop("type")

        from_ = datetime.datetime.fromisoformat(d.pop("from"))

        to = datetime.datetime.fromisoformat(d.pop("to"))

        start_in_range = d.pop("startInRange", UNSET)

        end_in_range = d.pop("endInRange", UNSET)

        inverted = d.pop("inverted", UNSET)

        process_mining_event_timespan_filter = cls(
            type_=type_,
            from_=from_,
            to=to,
            start_in_range=start_in_range,
            end_in_range=end_in_range,
            inverted=inverted,
        )

        process_mining_event_timespan_filter.additional_properties = d
        return process_mining_event_timespan_filter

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
