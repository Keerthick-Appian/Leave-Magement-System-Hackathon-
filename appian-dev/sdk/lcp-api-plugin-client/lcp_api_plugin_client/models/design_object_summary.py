from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="DesignObjectSummary")


@_attrs_define
class DesignObjectSummary:
    """A design object row in the cross-application object listing, including its type and last-modified metadata.

    Attributes:
        uuid (str): The Appian UUID identifier Example: _a-0000ef01-4394-8000-fc94-7f0000014e7a_12345.
        name (str): The display name Example: UserForm.
        type_ (str): The design object type name Example: INTERFACE.
        description (str | Unset): A text description Example: User input form.
        last_modified_by (None | str | Unset): Username of the user who last modified the object Example: john.smith.
        last_modified_on (None | str | Unset): Timestamp of the last modification Example: 2026-01-15 10:30:00.
        url (None | str | Unset): Absolute Appian Designer deep link for the object. Null for object types without a
            deep link. Falls back to a site-relative path if the site base URL cannot be resolved.
             Example: https://mysite.appiancloud.com/suite/design/koBmXAA4q7fH.
    """

    uuid: str
    name: str
    type_: str
    description: str | Unset = UNSET
    last_modified_by: None | str | Unset = UNSET
    last_modified_on: None | str | Unset = UNSET
    url: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        uuid = self.uuid

        name = self.name

        type_ = self.type_

        description = self.description

        last_modified_by: None | str | Unset
        if isinstance(self.last_modified_by, Unset):
            last_modified_by = UNSET
        else:
            last_modified_by = self.last_modified_by

        last_modified_on: None | str | Unset
        if isinstance(self.last_modified_on, Unset):
            last_modified_on = UNSET
        else:
            last_modified_on = self.last_modified_on

        url: None | str | Unset
        if isinstance(self.url, Unset):
            url = UNSET
        else:
            url = self.url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "uuid": uuid,
                "name": name,
                "type": type_,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if last_modified_by is not UNSET:
            field_dict["lastModifiedBy"] = last_modified_by
        if last_modified_on is not UNSET:
            field_dict["lastModifiedOn"] = last_modified_on
        if url is not UNSET:
            field_dict["url"] = url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        uuid = d.pop("uuid")

        name = d.pop("name")

        type_ = d.pop("type")

        description = d.pop("description", UNSET)

        def _parse_last_modified_by(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        last_modified_by = _parse_last_modified_by(d.pop("lastModifiedBy", UNSET))

        def _parse_last_modified_on(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        last_modified_on = _parse_last_modified_on(d.pop("lastModifiedOn", UNSET))

        def _parse_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        url = _parse_url(d.pop("url", UNSET))

        design_object_summary = cls(
            uuid=uuid,
            name=name,
            type_=type_,
            description=description,
            last_modified_by=last_modified_by,
            last_modified_on=last_modified_on,
            url=url,
        )

        design_object_summary.additional_properties = d
        return design_object_summary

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
