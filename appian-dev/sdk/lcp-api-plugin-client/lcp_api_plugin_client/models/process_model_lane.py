from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..models.process_model_lane_run_as import ProcessModelLaneRunAs
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.lane_label_style import LaneLabelStyle


T = TypeVar("T", bound="ProcessModelLane")


@_attrs_define
class ProcessModelLane:
    """A swimlane in an Appian Process Model. Lanes visually organize nodes by role.
    Nodes reference their lane by the lane's index in the process model's lanes array.
    Array order is visual order (top-to-bottom for horizontal, left-to-right for vertical).

        Attributes:
            label (str): Display name of the lane Example: Approvers.
            color (str | Unset): Background color (hex) Example: #E3F2FD.
            dimension (int | Unset): Lane width (for vertical) or height (for horizontal) in pixels
            is_vertical (bool | Unset): true = vertical lane, false or absent = horizontal (default)
            is_lane_assignment (bool | Unset): Whether this lane defines default task assignment for its nodes Default:
                False.
            attended (bool | Unset): true = attended (task), false = unattended (system).
                Only relevant when isLaneAssignment is true.
            assign_to (str | Unset): SAIL expression for assignee(s). Only relevant when isLaneAssignment is true
                and attended is true.
                 Example: group(toGroup(cons!APPROVER_GROUP), "user").
            run_as (ProcessModelLaneRunAs | Unset): Who the system runs as. Only relevant when isLaneAssignment is true
                and attended is false. INITIATOR or DESIGNER.
            label_style (LaneLabelStyle | Unset): Font styling for the lane's label
    """

    label: str
    color: str | Unset = UNSET
    dimension: int | Unset = UNSET
    is_vertical: bool | Unset = UNSET
    is_lane_assignment: bool | Unset = False
    attended: bool | Unset = UNSET
    assign_to: str | Unset = UNSET
    run_as: ProcessModelLaneRunAs | Unset = UNSET
    label_style: LaneLabelStyle | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        label = self.label

        color = self.color

        dimension = self.dimension

        is_vertical = self.is_vertical

        is_lane_assignment = self.is_lane_assignment

        attended = self.attended

        assign_to = self.assign_to

        run_as: str | Unset = UNSET
        if not isinstance(self.run_as, Unset):
            run_as = self.run_as.value

        label_style: dict[str, Any] | Unset = UNSET
        if not isinstance(self.label_style, Unset):
            label_style = self.label_style.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "label": label,
            }
        )
        if color is not UNSET:
            field_dict["color"] = color
        if dimension is not UNSET:
            field_dict["dimension"] = dimension
        if is_vertical is not UNSET:
            field_dict["isVertical"] = is_vertical
        if is_lane_assignment is not UNSET:
            field_dict["isLaneAssignment"] = is_lane_assignment
        if attended is not UNSET:
            field_dict["attended"] = attended
        if assign_to is not UNSET:
            field_dict["assignTo"] = assign_to
        if run_as is not UNSET:
            field_dict["runAs"] = run_as
        if label_style is not UNSET:
            field_dict["labelStyle"] = label_style

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.lane_label_style import LaneLabelStyle  # noqa: PLC0415

        d = dict(src_dict)
        label = d.pop("label")

        color = d.pop("color", UNSET)

        dimension = d.pop("dimension", UNSET)

        is_vertical = d.pop("isVertical", UNSET)

        is_lane_assignment = d.pop("isLaneAssignment", UNSET)

        attended = d.pop("attended", UNSET)

        assign_to = d.pop("assignTo", UNSET)

        _run_as = d.pop("runAs", UNSET)
        run_as: ProcessModelLaneRunAs | Unset
        if isinstance(_run_as, Unset):
            run_as = UNSET
        else:
            run_as = ProcessModelLaneRunAs(_run_as)

        _label_style = d.pop("labelStyle", UNSET)
        label_style: LaneLabelStyle | Unset
        if isinstance(_label_style, Unset):
            label_style = UNSET
        else:
            label_style = LaneLabelStyle.from_dict(_label_style)

        process_model_lane = cls(
            label=label,
            color=color,
            dimension=dimension,
            is_vertical=is_vertical,
            is_lane_assignment=is_lane_assignment,
            attended=attended,
            assign_to=assign_to,
            run_as=run_as,
            label_style=label_style,
        )

        return process_model_lane
