from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AuthorizationDetail")


@_attrs_define
class AuthorizationDetail:
    """An authorization detail per RFC 9396. Used in token exchange to specify
    the requested tool capabilities.

        Attributes:
            type_ (str): The type of authorization detail. Example: mcp_tool_capabilities.
            tool_urns (list[str] | Unset): List of tool URNs the caller is requesting access to. LCP evaluates each
                URN against instance configuration and returns only the enabled subset
                in the issued JWT's appian:ai:tools claim.
                 Example: ['urn:v1:customer-mcp:invoke_process_model:v1:opt-in:lcp-process-model-tools', 'urn:v1:customer-
                mcp:get_process_status:v1:opt-in:lcp-process-model-tools'].
    """

    type_: str
    tool_urns: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_

        tool_urns: list[str] | Unset = UNSET
        if not isinstance(self.tool_urns, Unset):
            tool_urns = self.tool_urns

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
            }
        )
        if tool_urns is not UNSET:
            field_dict["tool_urns"] = tool_urns

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_ = d.pop("type")

        tool_urns = cast(list[str], d.pop("tool_urns", UNSET))

        authorization_detail = cls(
            type_=type_,
            tool_urns=tool_urns,
        )

        authorization_detail.additional_properties = d
        return authorization_detail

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
