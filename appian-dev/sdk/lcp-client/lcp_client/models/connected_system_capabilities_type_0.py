from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ConnectedSystemCapabilitiesType0")


@_attrs_define
class ConnectedSystemCapabilitiesType0:
    """Available capabilities for this connected system. Only included when expand=capabilities is specified on the
    request.

        Attributes:
            test_connection (bool | Unset): Whether this connected system supports the test-connection action
            actions (bool | Unset): Whether this connected system supports action discovery via the /actions endpoint
    """

    test_connection: bool | Unset = UNSET
    actions: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        test_connection = self.test_connection

        actions = self.actions

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if test_connection is not UNSET:
            field_dict["testConnection"] = test_connection
        if actions is not UNSET:
            field_dict["actions"] = actions

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        test_connection = d.pop("testConnection", UNSET)

        actions = d.pop("actions", UNSET)

        connected_system_capabilities_type_0 = cls(
            test_connection=test_connection,
            actions=actions,
        )

        connected_system_capabilities_type_0.additional_properties = d
        return connected_system_capabilities_type_0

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
