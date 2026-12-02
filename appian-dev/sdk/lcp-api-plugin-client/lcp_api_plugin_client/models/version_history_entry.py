from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="VersionHistoryEntry")


@_attrs_define
class VersionHistoryEntry:
    """A single entry in an object's version history.

    Attributes:
        version (str): Opaque, object-type-specific version token. Pass this value verbatim to the object's typed GET
            endpoint via the ``version`` query parameter to retrieve the object as of this version. Do not parse or compute
            it. Empty when ``isDraft`` is true — a draft is not separately retrievable. Example: 3.
        is_current (bool): Whether this entry is the object's current (latest) version
        is_draft (bool | Unset): Whether this entry is unpublished working state rather than a committed snapshot. A
            draft entry has an empty ``version`` token and is what the typed GET returns when no ``version`` parameter is
            supplied; saving without publishing updates only this entry, leaving the numbered versions untouched. Only
            process models currently distinguish a draft from their published versions.
        name (str | Unset): Name of the object as of this version
        description (str | Unset): Description of the object as of this version, if any
        saved_by (str | Unset): Username of the user who saved this version, if available
        saved_on (datetime.datetime | Unset): Timestamp (ISO 8601) when this version was saved, if available
    """

    version: str
    is_current: bool
    is_draft: bool | Unset = UNSET
    name: str | Unset = UNSET
    description: str | Unset = UNSET
    saved_by: str | Unset = UNSET
    saved_on: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        version = self.version

        is_current = self.is_current

        is_draft = self.is_draft

        name = self.name

        description = self.description

        saved_by = self.saved_by

        saved_on: str | Unset = UNSET
        if not isinstance(self.saved_on, Unset):
            saved_on = self.saved_on.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "version": version,
                "isCurrent": is_current,
            }
        )
        if is_draft is not UNSET:
            field_dict["isDraft"] = is_draft
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description
        if saved_by is not UNSET:
            field_dict["savedBy"] = saved_by
        if saved_on is not UNSET:
            field_dict["savedOn"] = saved_on

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        version = d.pop("version")

        is_current = d.pop("isCurrent")

        is_draft = d.pop("isDraft", UNSET)

        name = d.pop("name", UNSET)

        description = d.pop("description", UNSET)

        saved_by = d.pop("savedBy", UNSET)

        _saved_on = d.pop("savedOn", UNSET)
        saved_on: datetime.datetime | Unset
        if isinstance(_saved_on, Unset):
            saved_on = UNSET
        else:
            saved_on = datetime.datetime.fromisoformat(_saved_on)

        version_history_entry = cls(
            version=version,
            is_current=is_current,
            is_draft=is_draft,
            name=name,
            description=description,
            saved_by=saved_by,
            saved_on=saved_on,
        )

        version_history_entry.additional_properties = d
        return version_history_entry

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
