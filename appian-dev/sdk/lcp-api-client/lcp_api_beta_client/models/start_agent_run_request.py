from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.start_agent_run_request_inputs_type_0 import StartAgentRunRequestInputsType0


T = TypeVar("T", bound="StartAgentRunRequest")


@_attrs_define
class StartAgentRunRequest:
    """
    Attributes:
        query (None | str | Unset): Optional user message to use as the initial query for the agent run. When provided,
            this is used as the query instead of the agent's guidance. Used by chat agents to pass the user's first message.
        inputs (None | StartAgentRunRequestInputsType0 | Unset): Map of input variable name to LcpTypedValueJson string.
            Each value is a JSON string in the #t/#v/#s LcpTypedValue format.
        version_id (int | None | Unset):
    """

    query: None | str | Unset = UNSET
    inputs: None | StartAgentRunRequestInputsType0 | Unset = UNSET
    version_id: int | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.start_agent_run_request_inputs_type_0 import StartAgentRunRequestInputsType0  # noqa: PLC0415

        query: None | str | Unset
        if isinstance(self.query, Unset):
            query = UNSET
        else:
            query = self.query

        inputs: dict[str, Any] | None | Unset
        if isinstance(self.inputs, Unset):
            inputs = UNSET
        elif isinstance(self.inputs, StartAgentRunRequestInputsType0):
            inputs = self.inputs.to_dict()
        else:
            inputs = self.inputs

        version_id: int | None | Unset
        if isinstance(self.version_id, Unset):
            version_id = UNSET
        else:
            version_id = self.version_id

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if query is not UNSET:
            field_dict["query"] = query
        if inputs is not UNSET:
            field_dict["inputs"] = inputs
        if version_id is not UNSET:
            field_dict["versionId"] = version_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.start_agent_run_request_inputs_type_0 import StartAgentRunRequestInputsType0  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_query(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        query = _parse_query(d.pop("query", UNSET))

        def _parse_inputs(data: object) -> None | StartAgentRunRequestInputsType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                inputs_type_0 = StartAgentRunRequestInputsType0.from_dict(data)

                return inputs_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | StartAgentRunRequestInputsType0 | Unset, data)

        inputs = _parse_inputs(d.pop("inputs", UNSET))

        def _parse_version_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        version_id = _parse_version_id(d.pop("versionId", UNSET))

        start_agent_run_request = cls(
            query=query,
            inputs=inputs,
            version_id=version_id,
        )

        return start_agent_run_request
