from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.process_model_tool_metadata import ProcessModelToolMetadata


T = TypeVar("T", bound="AgentToolToolMetadata")


@_attrs_define
class AgentToolToolMetadata:
    """Tool-type-specific metadata. At most one sub-object is present, and which one
    is determined by toolType.

        Attributes:
            process_model (ProcessModelToolMetadata | Unset): Metadata specific to process-model tools. Controls how process
                variable outputs are filtered
                when the tool completes.
    """

    process_model: ProcessModelToolMetadata | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        process_model: dict[str, Any] | Unset = UNSET
        if not isinstance(self.process_model, Unset):
            process_model = self.process_model.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if process_model is not UNSET:
            field_dict["processModel"] = process_model

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.process_model_tool_metadata import ProcessModelToolMetadata  # noqa: PLC0415

        d = dict(src_dict)
        _process_model = d.pop("processModel", UNSET)
        process_model: ProcessModelToolMetadata | Unset
        if isinstance(_process_model, Unset):
            process_model = UNSET
        else:
            process_model = ProcessModelToolMetadata.from_dict(_process_model)

        agent_tool_tool_metadata = cls(
            process_model=process_model,
        )

        agent_tool_tool_metadata.additional_properties = d
        return agent_tool_tool_metadata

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
