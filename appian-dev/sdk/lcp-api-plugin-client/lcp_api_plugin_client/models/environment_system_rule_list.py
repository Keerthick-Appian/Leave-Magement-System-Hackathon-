from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.environment_system_rule import EnvironmentSystemRule


T = TypeVar("T", bound="EnvironmentSystemRuleList")


@_attrs_define
class EnvironmentSystemRuleList:
    """The system rules under Appian's visible root — the Appian-authored rules the `a!` domain resolves and the expression
    editor offers. Visible system rules are also merged into `functions` under the `a` domain, so the two lists overlap;
    this one is the tree, and the palette is what this environment's toggles left of it.

        Attributes:
            items (list[EnvironmentSystemRule]):
            total_count (int):  Example: 281.
    """

    items: list[EnvironmentSystemRule]
    total_count: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        items = []
        for items_item_data in self.items:
            items_item = items_item_data.to_dict()
            items.append(items_item)

        total_count = self.total_count

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "items": items,
                "totalCount": total_count,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.environment_system_rule import EnvironmentSystemRule  # noqa: PLC0415

        d = dict(src_dict)
        items = []
        _items = d.pop("items")
        for items_item_data in _items:
            items_item = EnvironmentSystemRule.from_dict(items_item_data)

            items.append(items_item)

        total_count = d.pop("totalCount")

        environment_system_rule_list = cls(
            items=items,
            total_count=total_count,
        )

        environment_system_rule_list.additional_properties = d
        return environment_system_rule_list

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
