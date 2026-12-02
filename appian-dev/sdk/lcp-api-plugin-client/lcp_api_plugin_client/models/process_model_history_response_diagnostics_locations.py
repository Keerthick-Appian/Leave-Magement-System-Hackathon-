from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.process_model_history_response_diagnostics_locations_additional_property import (
        ProcessModelHistoryResponseDiagnosticsLocationsAdditionalProperty,
    )


T = TypeVar("T", bound="ProcessModelHistoryResponseDiagnosticsLocations")


@_attrs_define
class ProcessModelHistoryResponseDiagnosticsLocations:
    """Per-process location and recording status, keyed by process id as a string. Reported per process because one
    disabled process among ten readable ones makes the response partly ungradeable, and a single flag over the set would
    either hide that or condemn the nine.

    """

    additional_properties: dict[str, ProcessModelHistoryResponseDiagnosticsLocationsAdditionalProperty] = _attrs_field(
        init=False, factory=dict
    )

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}
        for prop_name, prop in self.additional_properties.items():
            field_dict[prop_name] = prop.to_dict()

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.process_model_history_response_diagnostics_locations_additional_property import (
            ProcessModelHistoryResponseDiagnosticsLocationsAdditionalProperty,  # noqa: PLC0415
        )

        d = dict(src_dict)
        process_model_history_response_diagnostics_locations = cls()

        additional_properties = {}
        for prop_name, prop_dict in d.items():
            additional_property = ProcessModelHistoryResponseDiagnosticsLocationsAdditionalProperty.from_dict(prop_dict)

            additional_properties[prop_name] = additional_property

        process_model_history_response_diagnostics_locations.additional_properties = additional_properties
        return process_model_history_response_diagnostics_locations

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> ProcessModelHistoryResponseDiagnosticsLocationsAdditionalProperty:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: ProcessModelHistoryResponseDiagnosticsLocationsAdditionalProperty) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
