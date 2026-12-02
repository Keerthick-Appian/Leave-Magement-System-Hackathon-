from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.agent_tool_tool_type import AgentToolToolType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.agent_tool_tool_metadata import AgentToolToolMetadata


T = TypeVar("T", bound="AgentTool")


@_attrs_define
class AgentTool:
    """A tool that can be used by an agent. The objectId references the underlying design object
    that callers will fetch to generate the tool schema.

        Attributes:
            id (UUID): Tool UUID from ai_agent_tool.id
            tool_type (AgentToolToolType): Type of tool. A tool whose persisted type is not in this list is omitted from the
                response.
                SYSTEM_TOOL is persisted but never returned: it identifies a platform-provided tool rather than a design object,
                so it has no objectId to report.
                GROUP, INTEGRATION_ACTION, INTEGRATION_CONTEXT and RECORD_ACTION are also persisted and are missing from this
                list in error. AP-67166 adds them.
                 Example: RULE.
            object_id (str): ID of the underlying design object from ai_agent_tl_obj_uuids table
            tool_metadata (AgentToolToolMetadata | Unset): Tool-type-specific metadata. At most one sub-object is present,
                and which one
                is determined by toolType.
    """

    id: UUID
    tool_type: AgentToolToolType
    object_id: str
    tool_metadata: AgentToolToolMetadata | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        tool_type = self.tool_type.value

        object_id = self.object_id

        tool_metadata: dict[str, Any] | Unset = UNSET
        if not isinstance(self.tool_metadata, Unset):
            tool_metadata = self.tool_metadata.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "toolType": tool_type,
                "objectId": object_id,
            }
        )
        if tool_metadata is not UNSET:
            field_dict["toolMetadata"] = tool_metadata

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.agent_tool_tool_metadata import AgentToolToolMetadata  # noqa: PLC0415

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        tool_type = AgentToolToolType(d.pop("toolType"))

        object_id = d.pop("objectId")

        _tool_metadata = d.pop("toolMetadata", UNSET)
        tool_metadata: AgentToolToolMetadata | Unset
        if isinstance(_tool_metadata, Unset):
            tool_metadata = UNSET
        else:
            tool_metadata = AgentToolToolMetadata.from_dict(_tool_metadata)

        agent_tool = cls(
            id=id,
            tool_type=tool_type,
            object_id=object_id,
            tool_metadata=tool_metadata,
        )

        agent_tool.additional_properties = d
        return agent_tool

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
