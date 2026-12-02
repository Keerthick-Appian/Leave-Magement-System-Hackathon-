from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="AgentTool")


@_attrs_define
class AgentTool:
    """A tool that can be used by an agent. The objectId references the underlying design object
    that callers will fetch to generate the tool schema.

        Attributes:
            id (UUID): Tool UUID from ai_agent_tool.id
            tool_type (str): Type of tool from ai_agent_tool.tool_type Example: RULE.
            object_id (str): ID of the underlying design object from ai_agent_tl_obj_uuids table
    """

    id: UUID
    tool_type: str
    object_id: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        tool_type = self.tool_type

        object_id = self.object_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "toolType": tool_type,
                "objectId": object_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        tool_type = d.pop("toolType")

        object_id = d.pop("objectId")

        agent_tool = cls(
            id=id,
            tool_type=tool_type,
            object_id=object_id,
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
