from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.agent_parameter_definition import AgentParameterDefinition
    from ..models.agent_test_case import AgentTestCase
    from ..models.agent_tool import AgentTool


T = TypeVar("T", bound="AgentDesignObject")


@_attrs_define
class AgentDesignObject:
    """An Agent represents an AI agent configuration with its guidance, tools, and variables.

    By default, only core properties (uuid, name, description, guidance) are returned.
    Use the `expand` query parameter to include nested resources:
    - `?expand=variables` - Include agent variables
    - `?expand=tools` - Include configured tools
    - `?expand=testCases` - Include test cases
    - `?expand=variables,tools,testCases` - Include all

        Attributes:
            uuid (UUID): Unique identifier
            name (str): Agent name
            description (None | str | Unset): Agent description
            guidance (None | str | Unset): Operational guardrails and instructions
            agent_version (None | Unset | UUID): Unique identifier capturing the current agent version
            variables (list[AgentParameterDefinition] | None | Unset): Agent variables. Only included when expand=variables
                is specified.
            tools (list[AgentTool] | None | Unset): Tools available to the agent. Only included when expand=tools is
                specified.
            test_cases (list[AgentTestCase] | None | Unset): Test cases for this agent version. Only included when
                expand=testCases is specified.
    """

    uuid: UUID
    name: str
    description: None | str | Unset = UNSET
    guidance: None | str | Unset = UNSET
    agent_version: None | Unset | UUID = UNSET
    variables: list[AgentParameterDefinition] | None | Unset = UNSET
    tools: list[AgentTool] | None | Unset = UNSET
    test_cases: list[AgentTestCase] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        uuid = str(self.uuid)

        name = self.name

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        guidance: None | str | Unset
        if isinstance(self.guidance, Unset):
            guidance = UNSET
        else:
            guidance = self.guidance

        agent_version: None | str | Unset
        if isinstance(self.agent_version, Unset):
            agent_version = UNSET
        elif isinstance(self.agent_version, UUID):
            agent_version = str(self.agent_version)
        else:
            agent_version = self.agent_version

        variables: list[dict[str, Any]] | None | Unset
        if isinstance(self.variables, Unset):
            variables = UNSET
        elif isinstance(self.variables, list):
            variables = []
            for variables_type_0_item_data in self.variables:
                variables_type_0_item = variables_type_0_item_data.to_dict()
                variables.append(variables_type_0_item)

        else:
            variables = self.variables

        tools: list[dict[str, Any]] | None | Unset
        if isinstance(self.tools, Unset):
            tools = UNSET
        elif isinstance(self.tools, list):
            tools = []
            for tools_type_0_item_data in self.tools:
                tools_type_0_item = tools_type_0_item_data.to_dict()
                tools.append(tools_type_0_item)

        else:
            tools = self.tools

        test_cases: list[dict[str, Any]] | None | Unset
        if isinstance(self.test_cases, Unset):
            test_cases = UNSET
        elif isinstance(self.test_cases, list):
            test_cases = []
            for test_cases_type_0_item_data in self.test_cases:
                test_cases_type_0_item = test_cases_type_0_item_data.to_dict()
                test_cases.append(test_cases_type_0_item)

        else:
            test_cases = self.test_cases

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
        if guidance is not UNSET:
            field_dict["guidance"] = guidance
        if agent_version is not UNSET:
            field_dict["agentVersion"] = agent_version
        if variables is not UNSET:
            field_dict["variables"] = variables
        if tools is not UNSET:
            field_dict["tools"] = tools
        if test_cases is not UNSET:
            field_dict["testCases"] = test_cases

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.agent_parameter_definition import AgentParameterDefinition  # noqa: PLC0415
        from ..models.agent_test_case import AgentTestCase  # noqa: PLC0415
        from ..models.agent_tool import AgentTool  # noqa: PLC0415

        d = dict(src_dict)
        uuid = UUID(d.pop("uuid"))

        name = d.pop("name")

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        def _parse_guidance(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        guidance = _parse_guidance(d.pop("guidance", UNSET))

        def _parse_agent_version(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                agent_version_type_0 = UUID(data)

                return agent_version_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        agent_version = _parse_agent_version(d.pop("agentVersion", UNSET))

        def _parse_variables(data: object) -> list[AgentParameterDefinition] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                variables_type_0 = []
                _variables_type_0 = data
                for variables_type_0_item_data in _variables_type_0:
                    variables_type_0_item = AgentParameterDefinition.from_dict(variables_type_0_item_data)

                    variables_type_0.append(variables_type_0_item)

                return variables_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[AgentParameterDefinition] | None | Unset, data)

        variables = _parse_variables(d.pop("variables", UNSET))

        def _parse_tools(data: object) -> list[AgentTool] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                tools_type_0 = []
                _tools_type_0 = data
                for tools_type_0_item_data in _tools_type_0:
                    tools_type_0_item = AgentTool.from_dict(tools_type_0_item_data)

                    tools_type_0.append(tools_type_0_item)

                return tools_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[AgentTool] | None | Unset, data)

        tools = _parse_tools(d.pop("tools", UNSET))

        def _parse_test_cases(data: object) -> list[AgentTestCase] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                test_cases_type_0 = []
                _test_cases_type_0 = data
                for test_cases_type_0_item_data in _test_cases_type_0:
                    test_cases_type_0_item = AgentTestCase.from_dict(test_cases_type_0_item_data)

                    test_cases_type_0.append(test_cases_type_0_item)

                return test_cases_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[AgentTestCase] | None | Unset, data)

        test_cases = _parse_test_cases(d.pop("testCases", UNSET))

        agent_design_object = cls(
            uuid=uuid,
            name=name,
            description=description,
            guidance=guidance,
            agent_version=agent_version,
            variables=variables,
            tools=tools,
            test_cases=test_cases,
        )

        agent_design_object.additional_properties = d
        return agent_design_object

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
