from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ReportActionsConfig")


@_attrs_define
class ReportActionsConfig:
    """
    Attributes:
        selected_action_uuids (list[str] | Unset): UUIDs of the related actions enabled for this report. Limited to 50
            as a reasonable upper bound for actions per report.
    """

    selected_action_uuids: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        selected_action_uuids: list[str] | Unset = UNSET
        if not isinstance(self.selected_action_uuids, Unset):
            selected_action_uuids = self.selected_action_uuids

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if selected_action_uuids is not UNSET:
            field_dict["selectedActionUuids"] = selected_action_uuids

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        selected_action_uuids = cast(list[str], d.pop("selectedActionUuids", UNSET))

        report_actions_config = cls(
            selected_action_uuids=selected_action_uuids,
        )

        report_actions_config.additional_properties = d
        return report_actions_config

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
