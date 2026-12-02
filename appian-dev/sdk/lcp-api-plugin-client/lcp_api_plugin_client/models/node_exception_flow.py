from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.node_exception_flow_delay_type_0 import NodeExceptionFlowDelayType0


T = TypeVar("T", bound="NodeExceptionFlow")


@_attrs_define
class NodeExceptionFlow:
    """Timer-driven exception flow (Other tab). Branches execution to a target node when a timer fires.

    Unlike escalations (which fire built-in actions like reassign or notify without branching the flow), an exception
    flow creates an alternative execution path.

    The delay specifies when the flow fires: delayFor + delayUnit for a duration in one unit (e.g. {"delayFor": 48,
    "delayUnit": "HOURS"}), per-unit fields (delayMinutes, delayHours, delayDays, delayWeeks, delayMonths, delayYears)
    for a duration spanning multiple units, or delayUntil for an absolute datetime expression. The three forms cannot be
    mixed in one request. delayUntil is always an expression and is written bare (no leading "="), like a deadline's
    time field. delayFor and the per-unit fields are each a whole number or an expression; an expression there needs a
    leading "=" to be recognized as one, and keeps it across a round-trip.

    When unsupported is true, the node has an exception flow with a trigger type this API cannot rebuild (e.g. a rule
    trigger). The target is reported so the agent knows the flow exists; sending it back unchanged preserves it.

    Set the exceptionFlow field to null to clear the exception flow.

        Attributes:
            target_node_id (int): The node this flow branches to when the timer fires. Must exist in the process model and
                cannot be the node itself. Example: 5.
            delay (NodeExceptionFlowDelayType0 | None | Unset): Timer delay before the exception flow fires. Use delayFor +
                delayUnit for a single-unit duration, per-unit fields for a mixed duration, or delayUntil for an absolute
                datetime expression. delayUntil is written bare (no leading "="); an expression for delayFor or a per-unit field
                keeps its leading "=". Null when unsupported is true. Example: {'delayFor': 48, 'delayUnit': 'HOURS'}.
            unsupported (bool | None | Unset): Read-only. True when the exception flow uses a trigger type this API cannot
                rebuild. The flow is reported so the agent knows it exists; sending it back unchanged preserves it.
    """

    target_node_id: int
    delay: NodeExceptionFlowDelayType0 | None | Unset = UNSET
    unsupported: bool | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.node_exception_flow_delay_type_0 import NodeExceptionFlowDelayType0  # noqa: PLC0415

        target_node_id = self.target_node_id

        delay: dict[str, Any] | None | Unset
        if isinstance(self.delay, Unset):
            delay = UNSET
        elif isinstance(self.delay, NodeExceptionFlowDelayType0):
            delay = self.delay.to_dict()
        else:
            delay = self.delay

        unsupported: bool | None | Unset
        if isinstance(self.unsupported, Unset):
            unsupported = UNSET
        else:
            unsupported = self.unsupported

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "targetNodeId": target_node_id,
            }
        )
        if delay is not UNSET:
            field_dict["delay"] = delay
        if unsupported is not UNSET:
            field_dict["unsupported"] = unsupported

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.node_exception_flow_delay_type_0 import NodeExceptionFlowDelayType0  # noqa: PLC0415

        d = dict(src_dict)
        target_node_id = d.pop("targetNodeId")

        def _parse_delay(data: object) -> NodeExceptionFlowDelayType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                delay_type_0 = NodeExceptionFlowDelayType0.from_dict(data)

                return delay_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(NodeExceptionFlowDelayType0 | None | Unset, data)

        delay = _parse_delay(d.pop("delay", UNSET))

        def _parse_unsupported(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        unsupported = _parse_unsupported(d.pop("unsupported", UNSET))

        node_exception_flow = cls(
            target_node_id=target_node_id,
            delay=delay,
            unsupported=unsupported,
        )

        return node_exception_flow
