from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="Application")


@_attrs_define
class Application:
    """Appian application metadata

    Attributes:
        uuid (str): The universally unique identifier of the application Example: 2723d382-da1c-4a19-af4f-86498eb7b6eb.
        name (str): The display name of the application Example: Customer Portal.
        id (int | Unset): The internal numeric identifier of the application Example: 12345.
        description (str | Unset): A text description of the application's purpose Example: Customer-facing application
            for managing accounts.
        prefix (str | Unset): The application prefix used for object naming conventions Example: CUST.
        url_identifier (str | Unset): The URL-friendly identifier used in application URLs Example: customer-portal.
        created_at (datetime.datetime | Unset): The timestamp when the application was created. Absent when unknown.
        modified_at (datetime.datetime | Unset): The timestamp when the application was last modified. Absent when
            unknown.
    """

    uuid: str
    name: str
    id: int | Unset = UNSET
    description: str | Unset = UNSET
    prefix: str | Unset = UNSET
    url_identifier: str | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    modified_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        uuid = self.uuid

        name = self.name

        id = self.id

        description = self.description

        prefix = self.prefix

        url_identifier = self.url_identifier

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        modified_at: str | Unset = UNSET
        if not isinstance(self.modified_at, Unset):
            modified_at = self.modified_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "uuid": uuid,
                "name": name,
            }
        )
        if id is not UNSET:
            field_dict["id"] = id
        if description is not UNSET:
            field_dict["description"] = description
        if prefix is not UNSET:
            field_dict["prefix"] = prefix
        if url_identifier is not UNSET:
            field_dict["urlIdentifier"] = url_identifier
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if modified_at is not UNSET:
            field_dict["modifiedAt"] = modified_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        uuid = d.pop("uuid")

        name = d.pop("name")

        id = d.pop("id", UNSET)

        description = d.pop("description", UNSET)

        prefix = d.pop("prefix", UNSET)

        url_identifier = d.pop("urlIdentifier", UNSET)

        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at, Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)

        _modified_at = d.pop("modifiedAt", UNSET)
        modified_at: datetime.datetime | Unset
        if isinstance(_modified_at, Unset):
            modified_at = UNSET
        else:
            modified_at = datetime.datetime.fromisoformat(_modified_at)

        application = cls(
            uuid=uuid,
            name=name,
            id=id,
            description=description,
            prefix=prefix,
            url_identifier=url_identifier,
            created_at=created_at,
            modified_at=modified_at,
        )

        application.additional_properties = d
        return application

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
