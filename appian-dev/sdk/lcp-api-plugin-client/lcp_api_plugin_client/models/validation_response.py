from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.error_item import ErrorItem


T = TypeVar("T", bound="ValidationResponse")


@_attrs_define
class ValidationResponse:
    """Result of validating a design object or expression.
    Diagnostics are split by severity: `errors` holds the ERROR-severity ones and only those, `warnings` the WARNING-
    severity ones and only those. The two flags say which list is non-empty and are not alternatives — an object can
    report both. An object whose only findings are warnings has `hasErrors: false` with an empty `errors` list and a
    non-empty `warnings` list, because such an object does save, publish and run.

        Attributes:
            has_errors (bool): Whether any ERROR-severity diagnostic was found — equivalently, whether `errors` is non-
                empty. False when the only findings are warnings.
            has_warnings (bool): Whether any WARNING-severity diagnostic was found. Always sent. Not an alternative to
                `hasErrors` — a response can set both, and a caller reading only `hasErrors` misses a model that saves,
                publishes and runs but that the process modeler flags.
            errors (list[ErrorItem]): The ERROR-severity diagnostics — what makes the object broken. Never contains a
                warning. Empty when nothing is broken.
            warnings (list[ErrorItem]): The WARNING-severity diagnostics — what the process modeler flags on a model that
                nonetheless saves, publishes and runs. Always sent, empty when there are none.
    """

    has_errors: bool
    has_warnings: bool
    errors: list[ErrorItem]
    warnings: list[ErrorItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        has_errors = self.has_errors

        has_warnings = self.has_warnings

        errors = []
        for errors_item_data in self.errors:
            errors_item = errors_item_data.to_dict()
            errors.append(errors_item)

        warnings = []
        for warnings_item_data in self.warnings:
            warnings_item = warnings_item_data.to_dict()
            warnings.append(warnings_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "hasErrors": has_errors,
                "hasWarnings": has_warnings,
                "errors": errors,
                "warnings": warnings,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.error_item import ErrorItem  # noqa: PLC0415

        d = dict(src_dict)
        has_errors = d.pop("hasErrors")

        has_warnings = d.pop("hasWarnings")

        errors = []
        _errors = d.pop("errors")
        for errors_item_data in _errors:
            errors_item = ErrorItem.from_dict(errors_item_data)

            errors.append(errors_item)

        warnings = []
        _warnings = d.pop("warnings")
        for warnings_item_data in _warnings:
            warnings_item = ErrorItem.from_dict(warnings_item_data)

            warnings.append(warnings_item)

        validation_response = cls(
            has_errors=has_errors,
            has_warnings=has_warnings,
            errors=errors,
            warnings=warnings,
        )

        validation_response.additional_properties = d
        return validation_response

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
