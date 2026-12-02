from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.bulk_execution_agent_test_case_inputs_type_0 import BulkExecutionAgentTestCaseInputsType0


T = TypeVar("T", bound="BulkExecutionAgentTestCase")


@_attrs_define
class BulkExecutionAgentTestCase:
    """
    Attributes:
        id (str):
        name (str):
        inputs (BulkExecutionAgentTestCaseInputsType0 | None | Unset): Map of input variable name to LcpTypedValueJson
            string.
    """

    id: str
    name: str
    inputs: BulkExecutionAgentTestCaseInputsType0 | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.bulk_execution_agent_test_case_inputs_type_0 import (
            BulkExecutionAgentTestCaseInputsType0,  # noqa: PLC0415
        )

        id = self.id

        name = self.name

        inputs: dict[str, Any] | None | Unset
        if isinstance(self.inputs, Unset):
            inputs = UNSET
        elif isinstance(self.inputs, BulkExecutionAgentTestCaseInputsType0):
            inputs = self.inputs.to_dict()
        else:
            inputs = self.inputs

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
            }
        )
        if inputs is not UNSET:
            field_dict["inputs"] = inputs

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.bulk_execution_agent_test_case_inputs_type_0 import (
            BulkExecutionAgentTestCaseInputsType0,  # noqa: PLC0415
        )

        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        def _parse_inputs(data: object) -> BulkExecutionAgentTestCaseInputsType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                inputs_type_0 = BulkExecutionAgentTestCaseInputsType0.from_dict(data)

                return inputs_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(BulkExecutionAgentTestCaseInputsType0 | None | Unset, data)

        inputs = _parse_inputs(d.pop("inputs", UNSET))

        bulk_execution_agent_test_case = cls(
            id=id,
            name=name,
            inputs=inputs,
        )

        bulk_execution_agent_test_case.additional_properties = d
        return bulk_execution_agent_test_case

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
