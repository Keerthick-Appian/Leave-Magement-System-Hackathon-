from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdateApplicationRequest")


@_attrs_define
class UpdateApplicationRequest:
    """Request body for updating an existing application's metadata. At least one field must be present. Nothing here can
    change what the application contains; `urlIdentifier` is read-only and is rejected as the only field in a body.

        Attributes:
            name (str | Unset): The new application display name (max 255 characters) Example: Broker Dealer Change Request.
            description (None | str | Unset): The new application description (max 2000 characters) Example: Application for
                managing broker dealer change requests.
            prefix (None | str | Unset): The new application prefix for object naming conventions (max 25 characters)
                Example: BDC.
    """

    name: str | Unset = UNSET
    description: None | str | Unset = UNSET
    prefix: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        prefix: None | str | Unset
        if isinstance(self.prefix, Unset):
            prefix = UNSET
        else:
            prefix = self.prefix

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description
        if prefix is not UNSET:
            field_dict["prefix"] = prefix

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name", UNSET)

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        def _parse_prefix(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        prefix = _parse_prefix(d.pop("prefix", UNSET))

        update_application_request = cls(
            name=name,
            description=description,
            prefix=prefix,
        )

        return update_application_request
