from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.screen import Screen


T = TypeVar("T", bound="CreateScreensResponse201Type1")


@_attrs_define
class CreateScreensResponse201Type1:
    """
    Attributes:
        screens (list[Screen] | Unset):
    """

    screens: list[Screen] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        screens: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.screens, Unset):
            screens = []
            for screens_item_data in self.screens:
                screens_item = screens_item_data.to_dict()
                screens.append(screens_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if screens is not UNSET:
            field_dict["screens"] = screens

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.screen import Screen  # noqa: PLC0415

        d = dict(src_dict)
        _screens = d.pop("screens", UNSET)
        screens: list[Screen] | Unset = UNSET
        if _screens is not UNSET:
            screens = []
            for screens_item_data in _screens:
                screens_item = Screen.from_dict(screens_item_data)

                screens.append(screens_item)

        create_screens_response_201_type_1 = cls(
            screens=screens,
        )

        create_screens_response_201_type_1.additional_properties = d
        return create_screens_response_201_type_1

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
