from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="ApplicationWrite")


@_attrs_define
class ApplicationWrite:
    """Request body for creating or updating an application.

    Attributes:
        name (str): Name of the application.
        description (None | str | Unset): Optional description of the application.
        url_identifier (str | Unset): URL-safe slug for the application (alphanumeric, hyphens, underscores;
            max 256 characters). Auto-generated from the application name if omitted.
            Must be unique across all applications.
    """

    name: str
    description: None | str | Unset = UNSET
    url_identifier: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        url_identifier = self.url_identifier

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if url_identifier is not UNSET:
            field_dict["urlIdentifier"] = url_identifier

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

        url_identifier = d.pop("urlIdentifier", UNSET)

        application_write = cls(
            name=name,
            description=description,
            url_identifier=url_identifier,
        )

        return application_write
