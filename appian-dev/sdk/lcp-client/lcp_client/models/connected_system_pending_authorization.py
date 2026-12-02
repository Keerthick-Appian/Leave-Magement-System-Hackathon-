from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="ConnectedSystemPendingAuthorization")


@_attrs_define
class ConnectedSystemPendingAuthorization:
    """Connected system which is pending authorization

    Attributes:
        appian_id (str):  Example: _a-0000abcd-1234-5678-90ef-abcdef012345_12345.
        name (str): Display name, for rendering to the user Example: Jira MCP.
    """

    appian_id: str
    name: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        appian_id = self.appian_id

        name = self.name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "appianId": appian_id,
                "name": name,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        appian_id = d.pop("appianId")

        name = d.pop("name")

        connected_system_pending_authorization = cls(
            appian_id=appian_id,
            name=name,
        )

        connected_system_pending_authorization.additional_properties = d
        return connected_system_pending_authorization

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
