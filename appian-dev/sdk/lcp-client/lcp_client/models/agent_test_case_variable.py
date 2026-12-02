from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AgentTestCaseVariable")


@_attrs_define
class AgentTestCaseVariable:
    """
    Attributes:
        agent_variable_id (UUID):
        expression (str):
        uuid (None | Unset | UUID):
        show_literal_value_field (bool | None | Unset):
    """

    agent_variable_id: UUID
    expression: str
    uuid: None | Unset | UUID = UNSET
    show_literal_value_field: bool | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        agent_variable_id = str(self.agent_variable_id)

        expression = self.expression

        uuid: None | str | Unset
        if isinstance(self.uuid, Unset):
            uuid = UNSET
        elif isinstance(self.uuid, UUID):
            uuid = str(self.uuid)
        else:
            uuid = self.uuid

        show_literal_value_field: bool | None | Unset
        if isinstance(self.show_literal_value_field, Unset):
            show_literal_value_field = UNSET
        else:
            show_literal_value_field = self.show_literal_value_field

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "agentVariableId": agent_variable_id,
                "expression": expression,
            }
        )
        if uuid is not UNSET:
            field_dict["uuid"] = uuid
        if show_literal_value_field is not UNSET:
            field_dict["showLiteralValueField"] = show_literal_value_field

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        agent_variable_id = UUID(d.pop("agentVariableId"))

        expression = d.pop("expression")

        def _parse_uuid(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                uuid_type_0 = UUID(data)

                return uuid_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        uuid = _parse_uuid(d.pop("uuid", UNSET))

        def _parse_show_literal_value_field(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        show_literal_value_field = _parse_show_literal_value_field(d.pop("showLiteralValueField", UNSET))

        agent_test_case_variable = cls(
            agent_variable_id=agent_variable_id,
            expression=expression,
            uuid=uuid,
            show_literal_value_field=show_literal_value_field,
        )

        agent_test_case_variable.additional_properties = d
        return agent_test_case_variable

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
