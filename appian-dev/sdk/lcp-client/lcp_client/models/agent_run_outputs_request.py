from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.agent_run_outputs_request_outputs import AgentRunOutputsRequestOutputs


T = TypeVar("T", bound="AgentRunOutputsRequest")


@_attrs_define
class AgentRunOutputsRequest:
    """Request body for setting agent run output variables

    Attributes:
        outputs (AgentRunOutputsRequestOutputs): Map of output variable name to LcpTypedValueJson string. Each value is
            a JSON string in the #t/#v/#s LcpTypedValue format.
    """

    outputs: AgentRunOutputsRequestOutputs

    def to_dict(self) -> dict[str, Any]:
        outputs = self.outputs.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "outputs": outputs,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.agent_run_outputs_request_outputs import AgentRunOutputsRequestOutputs  # noqa: PLC0415

        d = dict(src_dict)
        outputs = AgentRunOutputsRequestOutputs.from_dict(d.pop("outputs"))

        agent_run_outputs_request = cls(
            outputs=outputs,
        )

        return agent_run_outputs_request
