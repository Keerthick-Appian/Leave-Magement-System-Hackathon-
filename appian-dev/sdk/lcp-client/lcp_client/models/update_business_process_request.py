from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdateBusinessProcessRequest")


@_attrs_define
class UpdateBusinessProcessRequest:
    """Full replacement of a business process's core properties. Both name and
    description must be provided on every request. Use sub-resource
    endpoints for fields, filters, and sync schedule.

        Attributes:
            name (str): New display name.
            description (None | str): New description.
            exclude_weekends (bool | None | Unset): Working schedule setting to exclude weekends from duration calculations.
                If null/omitted, leaves current value unchanged.
    """

    name: str
    description: None | str
    exclude_weekends: bool | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        description: None | str
        description = self.description

        exclude_weekends: bool | None | Unset
        if isinstance(self.exclude_weekends, Unset):
            exclude_weekends = UNSET
        else:
            exclude_weekends = self.exclude_weekends

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "description": description,
            }
        )
        if exclude_weekends is not UNSET:
            field_dict["excludeWeekends"] = exclude_weekends

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        def _parse_description(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        description = _parse_description(d.pop("description"))

        def _parse_exclude_weekends(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        exclude_weekends = _parse_exclude_weekends(d.pop("excludeWeekends", UNSET))

        update_business_process_request = cls(
            name=name,
            description=description,
            exclude_weekends=exclude_weekends,
        )

        update_business_process_request.additional_properties = d
        return update_business_process_request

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
