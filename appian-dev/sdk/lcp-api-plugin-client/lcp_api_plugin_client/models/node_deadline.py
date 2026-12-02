from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.node_deadline_type import NodeDeadlineType
from ..models.node_deadline_units import NodeDeadlineUnits
from ..types import UNSET, Unset

T = TypeVar("T", bound="NodeDeadline")


@_attrs_define
class NodeDeadline:
    """Task deadline configuration (Other tab). Marks when a task is considered overdue.

    A RELATIVE deadline is a duration: an expression evaluating to a number plus a unit. An ABSOLUTE deadline is an
    expression evaluating to a Date and Time.

    Set the deadline field to null to clear the deadline.

        Attributes:
            type_ (NodeDeadlineType): How the deadline is expressed. Example: RELATIVE.
            time (str | Unset): The deadline value as an expression. For RELATIVE: evaluates to a number (e.g. "2",
                "pv!days"). For ABSOLUTE: evaluates to a Date and Time (e.g. "todatetime(pv!dueDate)"). Example: 2.
            units (NodeDeadlineUnits | Unset): For RELATIVE deadlines: the time unit. Required when type is RELATIVE.
                Example: DAYS.
    """

    type_: NodeDeadlineType
    time: str | Unset = UNSET
    units: NodeDeadlineUnits | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_.value

        time = self.time

        units: str | Unset = UNSET
        if not isinstance(self.units, Unset):
            units = self.units.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "type": type_,
            }
        )
        if time is not UNSET:
            field_dict["time"] = time
        if units is not UNSET:
            field_dict["units"] = units

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_ = NodeDeadlineType(d.pop("type"))

        time = d.pop("time", UNSET)

        _units = d.pop("units", UNSET)
        units: NodeDeadlineUnits | Unset
        if isinstance(_units, Unset):
            units = UNSET
        else:
            units = NodeDeadlineUnits(_units)

        node_deadline = cls(
            type_=type_,
            time=time,
            units=units,
        )

        return node_deadline
