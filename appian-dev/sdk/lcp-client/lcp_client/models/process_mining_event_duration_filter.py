from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ProcessMiningEventDurationFilter")


@_attrs_define
class ProcessMiningEventDurationFilter:
    """
    Attributes:
        type_ (str):
        min_duration_ms (int | Unset):
        max_duration_ms (int | Unset):
        inverted (bool | Unset):  Default: False.
    """

    type_: str
    min_duration_ms: int | Unset = UNSET
    max_duration_ms: int | Unset = UNSET
    inverted: bool | Unset = False
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_

        min_duration_ms = self.min_duration_ms

        max_duration_ms = self.max_duration_ms

        inverted = self.inverted

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
            }
        )
        if min_duration_ms is not UNSET:
            field_dict["minDurationMs"] = min_duration_ms
        if max_duration_ms is not UNSET:
            field_dict["maxDurationMs"] = max_duration_ms
        if inverted is not UNSET:
            field_dict["inverted"] = inverted

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_ = d.pop("type")

        min_duration_ms = d.pop("minDurationMs", UNSET)

        max_duration_ms = d.pop("maxDurationMs", UNSET)

        inverted = d.pop("inverted", UNSET)

        process_mining_event_duration_filter = cls(
            type_=type_,
            min_duration_ms=min_duration_ms,
            max_duration_ms=max_duration_ms,
            inverted=inverted,
        )

        process_mining_event_duration_filter.additional_properties = d
        return process_mining_event_duration_filter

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
