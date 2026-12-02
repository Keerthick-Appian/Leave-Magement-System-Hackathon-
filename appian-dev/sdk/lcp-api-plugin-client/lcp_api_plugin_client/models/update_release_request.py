from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdateReleaseRequest")


@_attrs_define
class UpdateReleaseRequest:
    """
    Attributes:
        name (str | Unset):
        description (str | Unset):
        is_active (bool | Unset):
        target_release_date (str | Unset): Target release date (YYYY-MM-DD). Empty string to clear.
    """

    name: str | Unset = UNSET
    description: str | Unset = UNSET
    is_active: bool | Unset = UNSET
    target_release_date: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        description = self.description

        is_active = self.is_active

        target_release_date = self.target_release_date

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description
        if is_active is not UNSET:
            field_dict["isActive"] = is_active
        if target_release_date is not UNSET:
            field_dict["targetReleaseDate"] = target_release_date

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name", UNSET)

        description = d.pop("description", UNSET)

        is_active = d.pop("isActive", UNSET)

        target_release_date = d.pop("targetReleaseDate", UNSET)

        update_release_request = cls(
            name=name,
            description=description,
            is_active=is_active,
            target_release_date=target_release_date,
        )

        return update_release_request
