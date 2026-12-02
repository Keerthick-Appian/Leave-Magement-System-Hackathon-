from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ApplicationMetadata")


@_attrs_define
class ApplicationMetadata:
    """An application's own properties, and **nothing about what it contains**. This is the whole body `/objects/batch`
    returns for an `APPLICATION` item and the whole body `PUT /applications/{appUuid}` answers with; `GET
    /applications/{appUuid}` returns it plus `defaultObjects`. The absence of a contents list is contractual: a client
    that writes this body to a file an agent edits must not make that agent responsible for maintaining the
    application's membership. `GET /applications/{appUuid}/manifest` is where the contents are answered.

        Attributes:
            uuid (str):  Example: 2723d382-da1c-4a19-af4f-86498eb7b6eb.
            name (str): Writable via `PUT /applications/{appUuid}`. Example: Accounts Payable.
            description (str | Unset): Writable via `PUT /applications/{appUuid}`. Empty string when unset, never absent.
                 Example: Invoice intake and approval.
            prefix (str | Unset): Empty string when unset, never absent. Example: AP.
            url_identifier (str | Unset): Read-only. Empty string when unset, never absent. Example: accounts-payable.
    """

    uuid: str
    name: str
    description: str | Unset = UNSET
    prefix: str | Unset = UNSET
    url_identifier: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        uuid = self.uuid

        name = self.name

        description = self.description

        prefix = self.prefix

        url_identifier = self.url_identifier

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "uuid": uuid,
                "name": name,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if prefix is not UNSET:
            field_dict["prefix"] = prefix
        if url_identifier is not UNSET:
            field_dict["urlIdentifier"] = url_identifier

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        uuid = d.pop("uuid")

        name = d.pop("name")

        description = d.pop("description", UNSET)

        prefix = d.pop("prefix", UNSET)

        url_identifier = d.pop("urlIdentifier", UNSET)

        application_metadata = cls(
            uuid=uuid,
            name=name,
            description=description,
            prefix=prefix,
            url_identifier=url_identifier,
        )

        application_metadata.additional_properties = d
        return application_metadata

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
