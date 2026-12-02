from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="ProcessModelRuntimeNameType0")


@_attrs_define
class ProcessModelRuntimeNameType0:
    """The name a running *instance* of this model takes, which is not the model's own `name`. Appian documents it as "the
    name of the process when this process model is executed", and it may be an expression. A map of locale code to
    value, and read-only: no request body accepts it.

    A leading `=` marks the value as an expression rather than a literal, and is the only thing that distinguishes the
    two — so it is reported as stored rather than stripped. Process models created through this API get `="<model name>
    - " & pp!starttime`, matching what Appian's own tooling writes.

    Omitted from list responses: reading it costs a further read of each model's detail.

        Example:
            {'en_US': '="Order Approval Process - " & pp!starttime'}

    """

    additional_properties: dict[str, str] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        process_model_runtime_name_type_0 = cls()

        process_model_runtime_name_type_0.additional_properties = d
        return process_model_runtime_name_type_0

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> str:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: str) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
