from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.agent_test_case_expected_output import AgentTestCaseExpectedOutput
    from ..models.agent_test_case_variable import AgentTestCaseVariable


T = TypeVar("T", bound="AgentTestCase")


@_attrs_define
class AgentTestCase:
    """
    Attributes:
        uuid (UUID):
        name (str):
        description (str):
        agent_test_case_variables (list[AgentTestCaseVariable] | None | Unset):
        expected_outputs (list[AgentTestCaseExpectedOutput] | None | Unset):
    """

    uuid: UUID
    name: str
    description: str
    agent_test_case_variables: list[AgentTestCaseVariable] | None | Unset = UNSET
    expected_outputs: list[AgentTestCaseExpectedOutput] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        uuid = str(self.uuid)

        name = self.name

        description = self.description

        agent_test_case_variables: list[dict[str, Any]] | None | Unset
        if isinstance(self.agent_test_case_variables, Unset):
            agent_test_case_variables = UNSET
        elif isinstance(self.agent_test_case_variables, list):
            agent_test_case_variables = []
            for agent_test_case_variables_type_0_item_data in self.agent_test_case_variables:
                agent_test_case_variables_type_0_item = agent_test_case_variables_type_0_item_data.to_dict()
                agent_test_case_variables.append(agent_test_case_variables_type_0_item)

        else:
            agent_test_case_variables = self.agent_test_case_variables

        expected_outputs: list[dict[str, Any]] | None | Unset
        if isinstance(self.expected_outputs, Unset):
            expected_outputs = UNSET
        elif isinstance(self.expected_outputs, list):
            expected_outputs = []
            for expected_outputs_type_0_item_data in self.expected_outputs:
                expected_outputs_type_0_item = expected_outputs_type_0_item_data.to_dict()
                expected_outputs.append(expected_outputs_type_0_item)

        else:
            expected_outputs = self.expected_outputs

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "uuid": uuid,
                "name": name,
                "description": description,
            }
        )
        if agent_test_case_variables is not UNSET:
            field_dict["agentTestCaseVariables"] = agent_test_case_variables
        if expected_outputs is not UNSET:
            field_dict["expectedOutputs"] = expected_outputs

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.agent_test_case_expected_output import AgentTestCaseExpectedOutput  # noqa: PLC0415
        from ..models.agent_test_case_variable import AgentTestCaseVariable  # noqa: PLC0415

        d = dict(src_dict)
        uuid = UUID(d.pop("uuid"))

        name = d.pop("name")

        description = d.pop("description")

        def _parse_agent_test_case_variables(data: object) -> list[AgentTestCaseVariable] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                agent_test_case_variables_type_0 = []
                _agent_test_case_variables_type_0 = data
                for agent_test_case_variables_type_0_item_data in _agent_test_case_variables_type_0:
                    agent_test_case_variables_type_0_item = AgentTestCaseVariable.from_dict(
                        agent_test_case_variables_type_0_item_data
                    )

                    agent_test_case_variables_type_0.append(agent_test_case_variables_type_0_item)

                return agent_test_case_variables_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[AgentTestCaseVariable] | None | Unset, data)

        agent_test_case_variables = _parse_agent_test_case_variables(d.pop("agentTestCaseVariables", UNSET))

        def _parse_expected_outputs(data: object) -> list[AgentTestCaseExpectedOutput] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                expected_outputs_type_0 = []
                _expected_outputs_type_0 = data
                for expected_outputs_type_0_item_data in _expected_outputs_type_0:
                    expected_outputs_type_0_item = AgentTestCaseExpectedOutput.from_dict(
                        expected_outputs_type_0_item_data
                    )

                    expected_outputs_type_0.append(expected_outputs_type_0_item)

                return expected_outputs_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[AgentTestCaseExpectedOutput] | None | Unset, data)

        expected_outputs = _parse_expected_outputs(d.pop("expectedOutputs", UNSET))

        agent_test_case = cls(
            uuid=uuid,
            name=name,
            description=description,
            agent_test_case_variables=agent_test_case_variables,
            expected_outputs=expected_outputs,
        )

        agent_test_case.additional_properties = d
        return agent_test_case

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
