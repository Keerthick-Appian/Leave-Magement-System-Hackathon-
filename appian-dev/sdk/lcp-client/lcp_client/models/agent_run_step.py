from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.agent_run_step_status import AgentRunStepStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.agent_run_step_error_type_0 import AgentRunStepErrorType0
    from ..models.agent_run_step_input_type_0 import AgentRunStepInputType0
    from ..models.agent_run_step_metadata_type_0 import AgentRunStepMetadataType0
    from ..models.agent_run_step_output_type_0 import AgentRunStepOutputType0


T = TypeVar("T", bound="AgentRunStep")


@_attrs_define
class AgentRunStep:
    """Individual execution step within an agent run

    Attributes:
        id (str):
        agent_run_id (str):
        step_number (int): Sequential step number within the run
        status (AgentRunStepStatus):
        step_type (str | Unset): Type of step (e.g., TOOL_CALL, LLM_RESPONSE, DECISION)
        input_ (AgentRunStepInputType0 | None | Unset):
        output (AgentRunStepOutputType0 | None | Unset):
        started_at (datetime.datetime | None | Unset):
        completed_at (datetime.datetime | None | Unset):
        duration_ms (int | None | Unset): Step duration in milliseconds
        error (AgentRunStepErrorType0 | None | Unset):
        metadata (AgentRunStepMetadataType0 | None | Unset): Additional step-specific metadata
    """

    id: str
    agent_run_id: str
    step_number: int
    status: AgentRunStepStatus
    step_type: str | Unset = UNSET
    input_: AgentRunStepInputType0 | None | Unset = UNSET
    output: AgentRunStepOutputType0 | None | Unset = UNSET
    started_at: datetime.datetime | None | Unset = UNSET
    completed_at: datetime.datetime | None | Unset = UNSET
    duration_ms: int | None | Unset = UNSET
    error: AgentRunStepErrorType0 | None | Unset = UNSET
    metadata: AgentRunStepMetadataType0 | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.agent_run_step_error_type_0 import AgentRunStepErrorType0  # noqa: PLC0415
        from ..models.agent_run_step_input_type_0 import AgentRunStepInputType0  # noqa: PLC0415
        from ..models.agent_run_step_metadata_type_0 import AgentRunStepMetadataType0  # noqa: PLC0415
        from ..models.agent_run_step_output_type_0 import AgentRunStepOutputType0  # noqa: PLC0415

        id = self.id

        agent_run_id = self.agent_run_id

        step_number = self.step_number

        status = self.status.value

        step_type = self.step_type

        input_: dict[str, Any] | None | Unset
        if isinstance(self.input_, Unset):
            input_ = UNSET
        elif isinstance(self.input_, AgentRunStepInputType0):
            input_ = self.input_.to_dict()
        else:
            input_ = self.input_

        output: dict[str, Any] | None | Unset
        if isinstance(self.output, Unset):
            output = UNSET
        elif isinstance(self.output, AgentRunStepOutputType0):
            output = self.output.to_dict()
        else:
            output = self.output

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

        duration_ms: int | None | Unset
        if isinstance(self.duration_ms, Unset):
            duration_ms = UNSET
        else:
            duration_ms = self.duration_ms

        error: dict[str, Any] | None | Unset
        if isinstance(self.error, Unset):
            error = UNSET
        elif isinstance(self.error, AgentRunStepErrorType0):
            error = self.error.to_dict()
        else:
            error = self.error

        metadata: dict[str, Any] | None | Unset
        if isinstance(self.metadata, Unset):
            metadata = UNSET
        elif isinstance(self.metadata, AgentRunStepMetadataType0):
            metadata = self.metadata.to_dict()
        else:
            metadata = self.metadata

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "agentRunId": agent_run_id,
                "stepNumber": step_number,
                "status": status,
            }
        )
        if step_type is not UNSET:
            field_dict["stepType"] = step_type
        if input_ is not UNSET:
            field_dict["input"] = input_
        if output is not UNSET:
            field_dict["output"] = output
        if started_at is not UNSET:
            field_dict["startedAt"] = started_at
        if completed_at is not UNSET:
            field_dict["completedAt"] = completed_at
        if duration_ms is not UNSET:
            field_dict["durationMs"] = duration_ms
        if error is not UNSET:
            field_dict["error"] = error
        if metadata is not UNSET:
            field_dict["metadata"] = metadata

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.agent_run_step_error_type_0 import AgentRunStepErrorType0  # noqa: PLC0415
        from ..models.agent_run_step_input_type_0 import AgentRunStepInputType0  # noqa: PLC0415
        from ..models.agent_run_step_metadata_type_0 import AgentRunStepMetadataType0  # noqa: PLC0415
        from ..models.agent_run_step_output_type_0 import AgentRunStepOutputType0  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id")

        agent_run_id = d.pop("agentRunId")

        step_number = d.pop("stepNumber")

        status = AgentRunStepStatus(d.pop("status"))

        step_type = d.pop("stepType", UNSET)

        def _parse_input_(data: object) -> AgentRunStepInputType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                input_type_0 = AgentRunStepInputType0.from_dict(data)

                return input_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AgentRunStepInputType0 | None | Unset, data)

        input_ = _parse_input_(d.pop("input", UNSET))

        def _parse_output(data: object) -> AgentRunStepOutputType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                output_type_0 = AgentRunStepOutputType0.from_dict(data)

                return output_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AgentRunStepOutputType0 | None | Unset, data)

        output = _parse_output(d.pop("output", UNSET))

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

        def _parse_duration_ms(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        duration_ms = _parse_duration_ms(d.pop("durationMs", UNSET))

        def _parse_error(data: object) -> AgentRunStepErrorType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                error_type_0 = AgentRunStepErrorType0.from_dict(data)

                return error_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AgentRunStepErrorType0 | None | Unset, data)

        error = _parse_error(d.pop("error", UNSET))

        def _parse_metadata(data: object) -> AgentRunStepMetadataType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                metadata_type_0 = AgentRunStepMetadataType0.from_dict(data)

                return metadata_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AgentRunStepMetadataType0 | None | Unset, data)

        metadata = _parse_metadata(d.pop("metadata", UNSET))

        agent_run_step = cls(
            id=id,
            agent_run_id=agent_run_id,
            step_number=step_number,
            status=status,
            step_type=step_type,
            input_=input_,
            output=output,
            started_at=started_at,
            completed_at=completed_at,
            duration_ms=duration_ms,
            error=error,
            metadata=metadata,
        )

        agent_run_step.additional_properties = d
        return agent_run_step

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
