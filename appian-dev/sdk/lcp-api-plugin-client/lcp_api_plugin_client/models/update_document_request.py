from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdateDocumentRequest")


@_attrs_define
class UpdateDocumentRequest:
    """Request body for updating an existing document's metadata

    Attributes:
        name (str | Unset): The new document name (max 255 characters, optional) Example: Updated Report.pdf.
        description (str | Unset): The new document description (max 4000 characters, optional) Example: Updated
            description for the report.
    """

    name: str | Unset = UNSET
    description: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        description = self.description

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name", UNSET)

        description = d.pop("description", UNSET)

        update_document_request = cls(
            name=name,
            description=description,
        )

        return update_document_request
