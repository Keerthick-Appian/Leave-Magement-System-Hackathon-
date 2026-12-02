from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ProcessMiningFollowerFilter")


@_attrs_define
class ProcessMiningFollowerFilter:
    """
    Attributes:
        type_ (str):
        from_activity (str):
        to_activity (str):
        direct (bool | Unset):  Default: False.
        never_follows (bool | Unset):  Default: False.
        inverted (bool | Unset):  Default: False.
    """

    type_: str
    from_activity: str
    to_activity: str
    direct: bool | Unset = False
    never_follows: bool | Unset = False
    inverted: bool | Unset = False
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_

        from_activity = self.from_activity

        to_activity = self.to_activity

        direct = self.direct

        never_follows = self.never_follows

        inverted = self.inverted

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
                "fromActivity": from_activity,
                "toActivity": to_activity,
            }
        )
        if direct is not UNSET:
            field_dict["direct"] = direct
        if never_follows is not UNSET:
            field_dict["neverFollows"] = never_follows
        if inverted is not UNSET:
            field_dict["inverted"] = inverted

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_ = d.pop("type")

        from_activity = d.pop("fromActivity")

        to_activity = d.pop("toActivity")

        direct = d.pop("direct", UNSET)

        never_follows = d.pop("neverFollows", UNSET)

        inverted = d.pop("inverted", UNSET)

        process_mining_follower_filter = cls(
            type_=type_,
            from_activity=from_activity,
            to_activity=to_activity,
            direct=direct,
            never_follows=never_follows,
            inverted=inverted,
        )

        process_mining_follower_filter.additional_properties = d
        return process_mining_follower_filter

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
