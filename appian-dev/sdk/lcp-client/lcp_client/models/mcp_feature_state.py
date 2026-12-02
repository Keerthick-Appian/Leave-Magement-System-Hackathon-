from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.mcp_tool_category import MCPToolCategory

T = TypeVar("T", bound="MCPFeatureState")


@_attrs_define
class MCPFeatureState:
    """Describes the MCP feature state for this instance: whether the MCP server
    is active and which tool categories are enabled.

        Attributes:
            enabled (bool): Whether the MCP server feature is active on this instance. Example: True.
            active_categories (list[MCPToolCategory]): Tool categories currently enabled on this instance. Example:
                ['invokeProcessModel', 'invokeExpressionRule'].
    """

    enabled: bool
    active_categories: list[MCPToolCategory]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        enabled = self.enabled

        active_categories = []
        for active_categories_item_data in self.active_categories:
            active_categories_item = active_categories_item_data.value
            active_categories.append(active_categories_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "enabled": enabled,
                "activeCategories": active_categories,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        enabled = d.pop("enabled")

        active_categories = []
        _active_categories = d.pop("activeCategories")
        for active_categories_item_data in _active_categories:
            active_categories_item = MCPToolCategory(active_categories_item_data)

            active_categories.append(active_categories_item)

        mcp_feature_state = cls(
            enabled=enabled,
            active_categories=active_categories,
        )

        mcp_feature_state.additional_properties = d
        return mcp_feature_state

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
