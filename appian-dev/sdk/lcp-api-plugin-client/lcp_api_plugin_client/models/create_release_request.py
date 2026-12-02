from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateReleaseRequest")


@_attrs_define
class CreateReleaseRequest:
    """
    Attributes:
        name (str):
        description (str | Unset):
        is_active (bool | Unset):  Default: True.
        target_release_date (str | Unset): Target release date (YYYY-MM-DD).
    """

    name: str
    description: str | Unset = UNSET
    is_active: bool | Unset = True
    target_release_date: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        description = self.description

        is_active = self.is_active

        target_release_date = self.target_release_date

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
            }
        )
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
        name = d.pop("name")

        description = d.pop("description", UNSET)

        is_active = d.pop("isActive", UNSET)

        target_release_date = d.pop("targetReleaseDate", UNSET)

        create_release_request = cls(
            name=name,
            description=description,
            is_active=is_active,
            target_release_date=target_release_date,
        )

        return create_release_request
