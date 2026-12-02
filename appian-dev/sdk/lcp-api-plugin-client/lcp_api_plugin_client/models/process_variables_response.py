from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.process_variables_response_variables import ProcessVariablesResponseVariables


T = TypeVar("T", bound="ProcessVariablesResponse")


@_attrs_define
class ProcessVariablesResponse:
    """The current runtime process-variable values of a process instance.

    Attributes:
        process_id (int): The runtime process instance id.
        variables (ProcessVariablesResponseVariables): Current runtime process-variable values keyed by variable name.
    """

    process_id: int
    variables: ProcessVariablesResponseVariables
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        process_id = self.process_id

        variables = self.variables.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "processId": process_id,
                "variables": variables,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.process_variables_response_variables import ProcessVariablesResponseVariables  # noqa: PLC0415

        d = dict(src_dict)
        process_id = d.pop("processId")

        variables = ProcessVariablesResponseVariables.from_dict(d.pop("variables"))

        process_variables_response = cls(
            process_id=process_id,
            variables=variables,
        )

        process_variables_response.additional_properties = d
        return process_variables_response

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
