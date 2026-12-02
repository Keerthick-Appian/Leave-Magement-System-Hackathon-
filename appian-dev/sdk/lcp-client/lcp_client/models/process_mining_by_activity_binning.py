from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ProcessMiningByActivityBinning")


@_attrs_define
class ProcessMiningByActivityBinning:
    """
    Attributes:
        type_ (str):
        selected_activities (list[str] | Unset):
    """

    type_: str
    selected_activities: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_

        selected_activities: list[str] | Unset = UNSET
        if not isinstance(self.selected_activities, Unset):
            selected_activities = self.selected_activities

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
            }
        )
        if selected_activities is not UNSET:
            field_dict["selectedActivities"] = selected_activities

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_ = d.pop("type")

        selected_activities = cast(list[str], d.pop("selectedActivities", UNSET))

        process_mining_by_activity_binning = cls(
            type_=type_,
            selected_activities=selected_activities,
        )

        process_mining_by_activity_binning.additional_properties = d
        return process_mining_by_activity_binning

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
