from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.error_item_severity import ErrorItemSeverity
from ..types import UNSET, Unset

T = TypeVar("T", bound="ErrorItem")


@_attrs_define
class ErrorItem:
    """A single validation diagnostic with source, message and severity.
    `severity` is not required because it is absent by endpoint: of the two payloads that use this schema, the
    diagnostics of a validation *report* (`POST /objects/{uuid}/validate`) are tagged with it, whereas the `details` of
    a refused write are not — a refusal is assembled from the platform validator's combined errors-and-warnings strings,
    which do not say which is which. Treat an absent `severity` as ERROR: for a refusal that is exact, since every
    listed problem is one the write was refused over.

        Attributes:
            message (str): Human-readable description of the problem and how to fix it Example: Node 'Orphan Step' has no
                outgoing flow, so the process stops there. Connect it to the next node, or to an end event if the process should
                finish. (Only an end event may have no outgoing flow.).
            source (str | Unset): What produced this diagnostic (e.g., field name, process node name, config property)
                Example: Orphan Step.
            severity (ErrorItemSeverity | Unset): ERROR means the object is broken: it will not run correctly, and a process
                model with one may be refused on publish. WARNING means the object saves, publishes and runs, but the process
                modeler flags it — most often a step with no outgoing flow. Expression diagnostics are always ERROR.
                 Example: WARNING.
    """

    message: str
    source: str | Unset = UNSET
    severity: ErrorItemSeverity | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        message = self.message

        source = self.source

        severity: str | Unset = UNSET
        if not isinstance(self.severity, Unset):
            severity = self.severity.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "message": message,
            }
        )
        if source is not UNSET:
            field_dict["source"] = source
        if severity is not UNSET:
            field_dict["severity"] = severity

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        message = d.pop("message")

        source = d.pop("source", UNSET)

        _severity = d.pop("severity", UNSET)
        severity: ErrorItemSeverity | Unset
        if isinstance(_severity, Unset):
            severity = UNSET
        else:
            severity = ErrorItemSeverity(_severity)

        error_item = cls(
            message=message,
            source=source,
            severity=severity,
        )

        error_item.additional_properties = d
        return error_item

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
