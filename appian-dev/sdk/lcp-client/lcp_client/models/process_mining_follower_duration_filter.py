from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ProcessMiningFollowerDurationFilter")


@_attrs_define
class ProcessMiningFollowerDurationFilter:
    """
    Attributes:
        type_ (str):
        from_activity (str):
        to_activity (str):
        direct (bool):
        min_duration_ms (int | Unset):
        max_duration_ms (int | Unset):
    """

    type_: str
    from_activity: str
    to_activity: str
    direct: bool
    min_duration_ms: int | Unset = UNSET
    max_duration_ms: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_

        from_activity = self.from_activity

        to_activity = self.to_activity

        direct = self.direct

        min_duration_ms = self.min_duration_ms

        max_duration_ms = self.max_duration_ms

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
                "fromActivity": from_activity,
                "toActivity": to_activity,
                "direct": direct,
            }
        )
        if min_duration_ms is not UNSET:
            field_dict["minDurationMs"] = min_duration_ms
        if max_duration_ms is not UNSET:
            field_dict["maxDurationMs"] = max_duration_ms

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_ = d.pop("type")

        from_activity = d.pop("fromActivity")

        to_activity = d.pop("toActivity")

        direct = d.pop("direct")

        min_duration_ms = d.pop("minDurationMs", UNSET)

        max_duration_ms = d.pop("maxDurationMs", UNSET)

        process_mining_follower_duration_filter = cls(
            type_=type_,
            from_activity=from_activity,
            to_activity=to_activity,
            direct=direct,
            min_duration_ms=min_duration_ms,
            max_duration_ms=max_duration_ms,
        )

        process_mining_follower_duration_filter.additional_properties = d
        return process_mining_follower_duration_filter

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
