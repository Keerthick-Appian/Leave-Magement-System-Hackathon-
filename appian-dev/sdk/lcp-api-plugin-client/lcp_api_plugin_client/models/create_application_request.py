from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateApplicationRequest")


@_attrs_define
class CreateApplicationRequest:
    """Request body for creating a new Appian application with default elements

    Attributes:
        name (str): The display name of the application Example: Customer Portal.
        description (None | str | Unset): A text description of the application's purpose Example: Customer-facing
            application for managing accounts.
        prefix (None | str | Unset): The application prefix used for object naming conventions (e.g., "CUST").
            If not provided, automatically generated from the application name.
             Example: CUST.
    """

    name: str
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

        field_dict.update(
            {
                "name": name,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if prefix is not UNSET:
            field_dict["prefix"] = prefix

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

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

        create_application_request = cls(
            name=name,
            description=description,
            prefix=prefix,
        )

        return create_application_request
