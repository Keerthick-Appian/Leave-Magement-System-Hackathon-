from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="NodeConnection")


@_attrs_define
class NodeConnection:
    """An outgoing connection (flow/arrow) from a process node to a target node.
    Direction is always from the owning node to `targetNodeId`.

        Attributes:
            target_node_id (int): ID of the node this connection points to. Must already exist in the process model.
                Example: 2.
            activity_chained (bool): Whether the flow is activity-chained. When true, on form submit the engine follows
                this connection and runs the next node synchronously while the user waits — as if part
                of a wizard — until the process ends, a non-chained connection is reached, or another
                attended node is encountered. Required so the connection's chaining behavior is always
                an explicit decision.
                 Example: False.
            overrides_assignment (bool | Unset): When chained, whether to override the assignment of the next attended
                activity so it
                is shown to the current user. Only meaningful when `activityChained` is true.
                 Default: False. Example: False.
            synchronize_data (bool | Unset): Whether to synchronize process variables across this flow. Default: False.
                Example: False.
            label (str | Unset): Optional flow label shown on the connection. Example: Approved.
            from_anchor (int | None | Unset): The face of the source node this flow leaves from: `0` top, `1` right, `2`
                bottom,
                `3` left, `4` exception (an error-handling flow, which leaves the bottom face beside
                the ordinary one).

                **Null is a state, not a default.** An unanchored flow is drawn as a single straight
                line between the two node centres, which is not what any face gives — so `0` means the
                top face and omitting the field means unanchored. On a write, omitting it leaves the
                pair of faces Appian computes from the two nodes' coordinates; supplying it overrides
                that choice. Two flows leaving one node on different faces are what keeps them from
                being drawn on top of each other.
                 Example: 0.
            to_anchor (int | None | Unset): The face of the target node this flow arrives at, with the same encoding as
                `fromAnchor`. Independent of it: one end can be pinned and the other left alone.
                 Example: 3.
    """

    target_node_id: int
    activity_chained: bool
    overrides_assignment: bool | Unset = False
    synchronize_data: bool | Unset = False
    label: str | Unset = UNSET
    from_anchor: int | None | Unset = UNSET
    to_anchor: int | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        target_node_id = self.target_node_id

        activity_chained = self.activity_chained

        overrides_assignment = self.overrides_assignment

        synchronize_data = self.synchronize_data

        label = self.label

        from_anchor: int | None | Unset
        if isinstance(self.from_anchor, Unset):
            from_anchor = UNSET
        else:
            from_anchor = self.from_anchor

        to_anchor: int | None | Unset
        if isinstance(self.to_anchor, Unset):
            to_anchor = UNSET
        else:
            to_anchor = self.to_anchor

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "targetNodeId": target_node_id,
                "activityChained": activity_chained,
            }
        )
        if overrides_assignment is not UNSET:
            field_dict["overridesAssignment"] = overrides_assignment
        if synchronize_data is not UNSET:
            field_dict["synchronizeData"] = synchronize_data
        if label is not UNSET:
            field_dict["label"] = label
        if from_anchor is not UNSET:
            field_dict["fromAnchor"] = from_anchor
        if to_anchor is not UNSET:
            field_dict["toAnchor"] = to_anchor

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        target_node_id = d.pop("targetNodeId")

        activity_chained = d.pop("activityChained")

        overrides_assignment = d.pop("overridesAssignment", UNSET)

        synchronize_data = d.pop("synchronizeData", UNSET)

        label = d.pop("label", UNSET)

        def _parse_from_anchor(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        from_anchor = _parse_from_anchor(d.pop("fromAnchor", UNSET))

        def _parse_to_anchor(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        to_anchor = _parse_to_anchor(d.pop("toAnchor", UNSET))

        node_connection = cls(
            target_node_id=target_node_id,
            activity_chained=activity_chained,
            overrides_assignment=overrides_assignment,
            synchronize_data=synchronize_data,
            label=label,
            from_anchor=from_anchor,
            to_anchor=to_anchor,
        )

        return node_connection
