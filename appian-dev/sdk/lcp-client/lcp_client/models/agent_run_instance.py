from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.agent_run_instance_status import AgentRunInstanceStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.agent_run_instance_error_type_0 import AgentRunInstanceErrorType0
    from ..models.agent_run_instance_expected_outputs_type_0 import AgentRunInstanceExpectedOutputsType0
    from ..models.agent_run_instance_input_type_0 import AgentRunInstanceInputType0
    from ..models.agent_run_instance_output_type_0 import AgentRunInstanceOutputType0
    from ..models.agent_run_instance_tags import AgentRunInstanceTags


T = TypeVar("T", bound="AgentRunInstance")


@_attrs_define
class AgentRunInstance:
    """
    Attributes:
        id (str):
        agent_uuid (UUID):
        status (AgentRunInstanceStatus):
        input_ (AgentRunInstanceInputType0 | None | Unset):
        output (AgentRunInstanceOutputType0 | None | Unset):
        created_at (datetime.datetime | Unset):
        created_by (None | str | Unset): Username of the user who initiated the run
        display_name (None | str | Unset): Human-readable preview of the run (e.g. first user message)
        agent_version_uuid (None | str | Unset): UUID identifying the version of the agent that was run. This version
            concept is specific to agents.
        num_tool_calls (int | None | Unset): Number of tool calls made during the run
        input_token_count (int | None | Unset): Number of input tokens consumed
        output_token_count (int | None | Unset): Number of output tokens consumed
        total_ai_actions (float | None | Unset): Total AI Actions consumed by this run
        started_at (datetime.datetime | None | Unset):
        completed_at (datetime.datetime | None | Unset):
        error (AgentRunInstanceErrorType0 | None | Unset):
        expected_outputs (AgentRunInstanceExpectedOutputsType0 | None | Unset): Expected output values for evaluation.
            Null when expand does not include expectedOutputs. Empty object for standard runs or when no expected outputs
            are defined.
        tags (AgentRunInstanceTags | Unset): Run metadata tags from the execution platform.
    """

    id: str
    agent_uuid: UUID
    status: AgentRunInstanceStatus
    input_: AgentRunInstanceInputType0 | None | Unset = UNSET
    output: AgentRunInstanceOutputType0 | None | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    created_by: None | str | Unset = UNSET
    display_name: None | str | Unset = UNSET
    agent_version_uuid: None | str | Unset = UNSET
    num_tool_calls: int | None | Unset = UNSET
    input_token_count: int | None | Unset = UNSET
    output_token_count: int | None | Unset = UNSET
    total_ai_actions: float | None | Unset = UNSET
    started_at: datetime.datetime | None | Unset = UNSET
    completed_at: datetime.datetime | None | Unset = UNSET
    error: AgentRunInstanceErrorType0 | None | Unset = UNSET
    expected_outputs: AgentRunInstanceExpectedOutputsType0 | None | Unset = UNSET
    tags: AgentRunInstanceTags | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.agent_run_instance_error_type_0 import AgentRunInstanceErrorType0  # noqa: PLC0415
        from ..models.agent_run_instance_expected_outputs_type_0 import AgentRunInstanceExpectedOutputsType0  # noqa: PLC0415
        from ..models.agent_run_instance_input_type_0 import AgentRunInstanceInputType0  # noqa: PLC0415
        from ..models.agent_run_instance_output_type_0 import AgentRunInstanceOutputType0  # noqa: PLC0415

        id = self.id

        agent_uuid = str(self.agent_uuid)

        status = self.status.value

        input_: dict[str, Any] | None | Unset
        if isinstance(self.input_, Unset):
            input_ = UNSET
        elif isinstance(self.input_, AgentRunInstanceInputType0):
            input_ = self.input_.to_dict()
        else:
            input_ = self.input_

        output: dict[str, Any] | None | Unset
        if isinstance(self.output, Unset):
            output = UNSET
        elif isinstance(self.output, AgentRunInstanceOutputType0):
            output = self.output.to_dict()
        else:
            output = self.output

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        created_by: None | str | Unset
        if isinstance(self.created_by, Unset):
            created_by = UNSET
        else:
            created_by = self.created_by

        display_name: None | str | Unset
        if isinstance(self.display_name, Unset):
            display_name = UNSET
        else:
            display_name = self.display_name

        agent_version_uuid: None | str | Unset
        if isinstance(self.agent_version_uuid, Unset):
            agent_version_uuid = UNSET
        else:
            agent_version_uuid = self.agent_version_uuid

        num_tool_calls: int | None | Unset
        if isinstance(self.num_tool_calls, Unset):
            num_tool_calls = UNSET
        else:
            num_tool_calls = self.num_tool_calls

        input_token_count: int | None | Unset
        if isinstance(self.input_token_count, Unset):
            input_token_count = UNSET
        else:
            input_token_count = self.input_token_count

        output_token_count: int | None | Unset
        if isinstance(self.output_token_count, Unset):
            output_token_count = UNSET
        else:
            output_token_count = self.output_token_count

        total_ai_actions: float | None | Unset
        if isinstance(self.total_ai_actions, Unset):
            total_ai_actions = UNSET
        else:
            total_ai_actions = self.total_ai_actions

        started_at: None | str | Unset
        if isinstance(self.started_at, Unset):
            started_at = UNSET
        elif isinstance(self.started_at, datetime.datetime):
            started_at = self.started_at.isoformat()
        else:
            started_at = self.started_at

        completed_at: None | str | Unset
        if isinstance(self.completed_at, Unset):
            completed_at = UNSET
        elif isinstance(self.completed_at, datetime.datetime):
            completed_at = self.completed_at.isoformat()
        else:
            completed_at = self.completed_at

        error: dict[str, Any] | None | Unset
        if isinstance(self.error, Unset):
            error = UNSET
        elif isinstance(self.error, AgentRunInstanceErrorType0):
            error = self.error.to_dict()
        else:
            error = self.error

        expected_outputs: dict[str, Any] | None | Unset
        if isinstance(self.expected_outputs, Unset):
            expected_outputs = UNSET
        elif isinstance(self.expected_outputs, AgentRunInstanceExpectedOutputsType0):
            expected_outputs = self.expected_outputs.to_dict()
        else:
            expected_outputs = self.expected_outputs

        tags: dict[str, Any] | Unset = UNSET
        if not isinstance(self.tags, Unset):
            tags = self.tags.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "agentUuid": agent_uuid,
                "status": status,
            }
        )
        if input_ is not UNSET:
            field_dict["input"] = input_
        if output is not UNSET:
            field_dict["output"] = output
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if created_by is not UNSET:
            field_dict["createdBy"] = created_by
        if display_name is not UNSET:
            field_dict["displayName"] = display_name
        if agent_version_uuid is not UNSET:
            field_dict["agentVersionUuid"] = agent_version_uuid
        if num_tool_calls is not UNSET:
            field_dict["numToolCalls"] = num_tool_calls
        if input_token_count is not UNSET:
            field_dict["inputTokenCount"] = input_token_count
        if output_token_count is not UNSET:
            field_dict["outputTokenCount"] = output_token_count
        if total_ai_actions is not UNSET:
            field_dict["totalAiActions"] = total_ai_actions
        if started_at is not UNSET:
            field_dict["startedAt"] = started_at
        if completed_at is not UNSET:
            field_dict["completedAt"] = completed_at
        if error is not UNSET:
            field_dict["error"] = error
        if expected_outputs is not UNSET:
            field_dict["expectedOutputs"] = expected_outputs
        if tags is not UNSET:
            field_dict["tags"] = tags

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.agent_run_instance_error_type_0 import AgentRunInstanceErrorType0  # noqa: PLC0415
        from ..models.agent_run_instance_expected_outputs_type_0 import AgentRunInstanceExpectedOutputsType0  # noqa: PLC0415
        from ..models.agent_run_instance_input_type_0 import AgentRunInstanceInputType0  # noqa: PLC0415
        from ..models.agent_run_instance_output_type_0 import AgentRunInstanceOutputType0  # noqa: PLC0415
        from ..models.agent_run_instance_tags import AgentRunInstanceTags  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id")

        agent_uuid = UUID(d.pop("agentUuid"))

        status = AgentRunInstanceStatus(d.pop("status"))

        def _parse_input_(data: object) -> AgentRunInstanceInputType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                input_type_0 = AgentRunInstanceInputType0.from_dict(data)

                return input_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AgentRunInstanceInputType0 | None | Unset, data)

        input_ = _parse_input_(d.pop("input", UNSET))

        def _parse_output(data: object) -> AgentRunInstanceOutputType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                output_type_0 = AgentRunInstanceOutputType0.from_dict(data)

                return output_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AgentRunInstanceOutputType0 | None | Unset, data)

        output = _parse_output(d.pop("output", UNSET))

        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at, Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)

        def _parse_created_by(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        created_by = _parse_created_by(d.pop("createdBy", UNSET))

        def _parse_display_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        display_name = _parse_display_name(d.pop("displayName", UNSET))

        def _parse_agent_version_uuid(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        agent_version_uuid = _parse_agent_version_uuid(d.pop("agentVersionUuid", UNSET))

        def _parse_num_tool_calls(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        num_tool_calls = _parse_num_tool_calls(d.pop("numToolCalls", UNSET))

        def _parse_input_token_count(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        input_token_count = _parse_input_token_count(d.pop("inputTokenCount", UNSET))

        def _parse_output_token_count(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        output_token_count = _parse_output_token_count(d.pop("outputTokenCount", UNSET))

        def _parse_total_ai_actions(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        total_ai_actions = _parse_total_ai_actions(d.pop("totalAiActions", UNSET))

        def _parse_started_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                started_at_type_0 = datetime.datetime.fromisoformat(data)

                return started_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        started_at = _parse_started_at(d.pop("startedAt", UNSET))

        def _parse_completed_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                completed_at_type_0 = datetime.datetime.fromisoformat(data)

                return completed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        completed_at = _parse_completed_at(d.pop("completedAt", UNSET))

        def _parse_error(data: object) -> AgentRunInstanceErrorType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                error_type_0 = AgentRunInstanceErrorType0.from_dict(data)

                return error_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AgentRunInstanceErrorType0 | None | Unset, data)

        error = _parse_error(d.pop("error", UNSET))

        def _parse_expected_outputs(data: object) -> AgentRunInstanceExpectedOutputsType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                expected_outputs_type_0 = AgentRunInstanceExpectedOutputsType0.from_dict(data)

                return expected_outputs_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AgentRunInstanceExpectedOutputsType0 | None | Unset, data)

        expected_outputs = _parse_expected_outputs(d.pop("expectedOutputs", UNSET))

        _tags = d.pop("tags", UNSET)
        tags: AgentRunInstanceTags | Unset
        if isinstance(_tags, Unset):
            tags = UNSET
        else:
            tags = AgentRunInstanceTags.from_dict(_tags)

        agent_run_instance = cls(
            id=id,
            agent_uuid=agent_uuid,
            status=status,
            input_=input_,
            output=output,
            created_at=created_at,
            created_by=created_by,
            display_name=display_name,
            agent_version_uuid=agent_version_uuid,
            num_tool_calls=num_tool_calls,
            input_token_count=input_token_count,
            output_token_count=output_token_count,
            total_ai_actions=total_ai_actions,
            started_at=started_at,
            completed_at=completed_at,
            error=error,
            expected_outputs=expected_outputs,
            tags=tags,
        )

        agent_run_instance.additional_properties = d
        return agent_run_instance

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
