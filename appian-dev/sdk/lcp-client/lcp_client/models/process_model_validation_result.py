from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.process_model_diagnostic import ProcessModelDiagnostic


T = TypeVar("T", bound="ProcessModelValidationResult")


@_attrs_define
class ProcessModelValidationResult:
    """
    Attributes:
        valid (bool): True if the draft has no errors (warnings are allowed)
        diagnostics (list[ProcessModelDiagnostic]):
    """

    valid: bool
    diagnostics: list[ProcessModelDiagnostic]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        valid = self.valid

        diagnostics = []
        for diagnostics_item_data in self.diagnostics:
            diagnostics_item = diagnostics_item_data.to_dict()
            diagnostics.append(diagnostics_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "valid": valid,
                "diagnostics": diagnostics,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.process_model_diagnostic import ProcessModelDiagnostic  # noqa: PLC0415

        d = dict(src_dict)
        valid = d.pop("valid")

        diagnostics = []
        _diagnostics = d.pop("diagnostics")
        for diagnostics_item_data in _diagnostics:
            diagnostics_item = ProcessModelDiagnostic.from_dict(diagnostics_item_data)

            diagnostics.append(diagnostics_item)

        process_model_validation_result = cls(
            valid=valid,
            diagnostics=diagnostics,
        )

        process_model_validation_result.additional_properties = d
        return process_model_validation_result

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
