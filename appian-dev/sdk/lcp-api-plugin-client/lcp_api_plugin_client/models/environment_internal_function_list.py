from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="EnvironmentInternalFunctionList")


@_attrs_define
class EnvironmentInternalFunctionList:
    """Domain-qualified names the evaluator holds that the palette does not. A name here exists but is not a supported
    function — neither "no such function" nor "fine".

        Attributes:
            items (list[str]):  Example: ['fn!evalisolatedui_appian_internal'].
            total_count (int):  Example: 412.
    """

    items: list[str]
    total_count: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        items = self.items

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
        d = dict(src_dict)
        items = cast(list[str], d.pop("items"))

        total_count = d.pop("totalCount")

        environment_internal_function_list = cls(
            items=items,
            total_count=total_count,
        )

        environment_internal_function_list.additional_properties = d
        return environment_internal_function_list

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
