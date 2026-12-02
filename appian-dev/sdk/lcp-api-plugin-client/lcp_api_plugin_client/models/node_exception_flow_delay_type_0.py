from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="NodeExceptionFlowDelayType0")


@_attrs_define
class NodeExceptionFlowDelayType0:
    """Timer delay before the exception flow fires. Use delayFor + delayUnit for a single-unit duration, per-unit fields
    for a mixed duration, or delayUntil for an absolute datetime expression. delayUntil is written bare (no leading
    "="); an expression for delayFor or a per-unit field keeps its leading "=". Null when unsupported is true.

        Example:
            {'delayFor': 48, 'delayUnit': 'HOURS'}

    """

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        node_exception_flow_delay_type_0 = cls()

        node_exception_flow_delay_type_0.additional_properties = d
        return node_exception_flow_delay_type_0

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
