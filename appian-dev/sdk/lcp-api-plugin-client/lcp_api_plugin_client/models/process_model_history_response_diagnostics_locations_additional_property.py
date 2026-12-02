from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ProcessModelHistoryResponseDiagnosticsLocationsAdditionalProperty")


@_attrs_define
class ProcessModelHistoryResponseDiagnosticsLocationsAdditionalProperty:
    """
    Attributes:
        recording_disabled (bool | Unset):
        history_location (str | Unset):
        pending_in_audit_log (bool | Unset):
        viewable (bool | Unset):
    """

    recording_disabled: bool | Unset = UNSET
    history_location: str | Unset = UNSET
    pending_in_audit_log: bool | Unset = UNSET
    viewable: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        recording_disabled = self.recording_disabled

        history_location = self.history_location

        pending_in_audit_log = self.pending_in_audit_log

        viewable = self.viewable

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if recording_disabled is not UNSET:
            field_dict["recordingDisabled"] = recording_disabled
        if history_location is not UNSET:
            field_dict["historyLocation"] = history_location
        if pending_in_audit_log is not UNSET:
            field_dict["pendingInAuditLog"] = pending_in_audit_log
        if viewable is not UNSET:
            field_dict["viewable"] = viewable

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        recording_disabled = d.pop("recordingDisabled", UNSET)

        history_location = d.pop("historyLocation", UNSET)

        pending_in_audit_log = d.pop("pendingInAuditLog", UNSET)

        viewable = d.pop("viewable", UNSET)

        process_model_history_response_diagnostics_locations_additional_property = cls(
            recording_disabled=recording_disabled,
            history_location=history_location,
            pending_in_audit_log=pending_in_audit_log,
            viewable=viewable,
        )

        process_model_history_response_diagnostics_locations_additional_property.additional_properties = d
        return process_model_history_response_diagnostics_locations_additional_property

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
