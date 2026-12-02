from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ProcessModelToolMetadata")


@_attrs_define
class ProcessModelToolMetadata:
    """Metadata specific to process-model tools. Controls how process variable outputs are filtered
    when the tool completes.

        Attributes:
            exclude_inputs_and_hidden (bool | Unset): When true, the process-model tool's result excludes both input-
                parameter
                (parameterMode ∈ {INPUT, INPUT_OUTPUT}) and hidden (hidden == true) variables,
                keeping only genuine outputs. When false/absent, all variables are returned
                (byte-identical to pre-feature behavior).
                 Default: False.
    """

    exclude_inputs_and_hidden: bool | Unset = False
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        exclude_inputs_and_hidden = self.exclude_inputs_and_hidden

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if exclude_inputs_and_hidden is not UNSET:
            field_dict["excludeInputsAndHidden"] = exclude_inputs_and_hidden

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        exclude_inputs_and_hidden = d.pop("excludeInputsAndHidden", UNSET)

        process_model_tool_metadata = cls(
            exclude_inputs_and_hidden=exclude_inputs_and_hidden,
        )

        process_model_tool_metadata.additional_properties = d
        return process_model_tool_metadata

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
