from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="AgentRunStepDelta")


@_attrs_define
class AgentRunStepDelta:
    """Token-level text chunk for a step that is actively streaming. Emitted as SSE event type `step_delta`.

    Attributes:
        step_id (str): The step ID this delta belongs to
        agent_run_id (str): The agent run ID
        delta (str): The incremental text chunk
    """

    step_id: str
    agent_run_id: str
    delta: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        step_id = self.step_id

        agent_run_id = self.agent_run_id

        delta = self.delta

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "stepId": step_id,
                "agentRunId": agent_run_id,
                "delta": delta,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        step_id = d.pop("stepId")

        agent_run_id = d.pop("agentRunId")

        delta = d.pop("delta")

        agent_run_step_delta = cls(
            step_id=step_id,
            agent_run_id=agent_run_id,
            delta=delta,
        )

        agent_run_step_delta.additional_properties = d
        return agent_run_step_delta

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
