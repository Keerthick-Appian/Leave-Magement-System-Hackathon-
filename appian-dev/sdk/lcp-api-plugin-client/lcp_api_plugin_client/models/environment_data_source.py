from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="EnvironmentDataSource")


@_attrs_define
class EnvironmentDataSource:
    """One data source. Deliberately just the three identifying fields: the platform also holds the connection URL, the
    username and the password for each, and this response is written to a file on a developer's machine.

        Attributes:
            name (str): The name an object references the data source by. Example: jdbc/AppianAnywhere.
            uuid (str):  Example: 8f0a1b2c-3d4e-5f60-7182-93a4b5c6d7e8.
            type_ (str | Unset): The database type identifier. Example: MYSQL.
            type_name (str | Unset): The database type's display name. Example: MySQL.
    """

    name: str
    uuid: str
    type_: str | Unset = UNSET
    type_name: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        uuid = self.uuid

        type_ = self.type_

        type_name = self.type_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "uuid": uuid,
            }
        )
        if type_ is not UNSET:
            field_dict["type"] = type_
        if type_name is not UNSET:
            field_dict["typeName"] = type_name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        uuid = d.pop("uuid")

        type_ = d.pop("type", UNSET)

        type_name = d.pop("typeName", UNSET)

        environment_data_source = cls(
            name=name,
            uuid=uuid,
            type_=type_,
            type_name=type_name,
        )

        environment_data_source.additional_properties = d
        return environment_data_source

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
