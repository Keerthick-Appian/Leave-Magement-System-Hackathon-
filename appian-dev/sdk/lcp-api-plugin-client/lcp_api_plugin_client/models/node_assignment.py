from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.node_assignment_reassign_privileges import NodeAssignmentReassignPrivileges
from ..models.node_assignment_run_as import NodeAssignmentRunAs
from ..types import UNSET, Unset

T = TypeVar("T", bound="NodeAssignment")


@_attrs_define
class NodeAssignment:
    """Assignment tab configuration for activity nodes.

    Specify exactly one of: assignTo (expression), assignToUsers (direct users), or assignToGroups (direct groups).
    Omit all to leave the node unassigned.

        Attributes:
            attended (bool | Unset): true = attended (task assigned to user), false = unattended (system executes).
                Defaulted for ATTENDED_ONLY/UNATTENDED_ONLY nodes. Required for ATTENDED_OR_UNATTENDED nodes.
            assign_to (str | Unset): An Appian SAIL expression. Validated on create/update via two-pass validation (parse +
                eval). Invalid expressions are rejected with HTTP 400.
            assign_to_users (list[str] | Unset): Direct user assignment by username(s). Attended only.
                Mutually exclusive with assignTo and assignToGroups.
                 Example: ['john.doe'].
            assign_to_groups (list[str] | Unset): Direct group assignment by group UUID(s). Attended only.
                Mutually exclusive with assignTo and assignToUsers.
                 Example: ['_e-0000f003-122a-8000-9af5-01075c01075c_58'].
            reassign_privileges (NodeAssignmentReassignPrivileges | Unset): Reassignment privilege for assignees. Attended
                only.
                NONE, REJECT_ONLY, REASSIGN_WITHIN_POOL, REASSIGN_TO_ANY.
                Default: REASSIGN_TO_ANY.
                 Example: REASSIGN_TO_ANY.
            run_as (NodeAssignmentRunAs | Unset): Who the system runs as. Unattended only.
                INITIATOR or DESIGNER. Default: INITIATOR.
                 Example: INITIATOR.
            override_lane (bool | Unset): Override swimlane assignment for this node. Default false. Default: False.
    """

    attended: bool | Unset = UNSET
    assign_to: str | Unset = UNSET
    assign_to_users: list[str] | Unset = UNSET
    assign_to_groups: list[str] | Unset = UNSET
    reassign_privileges: NodeAssignmentReassignPrivileges | Unset = UNSET
    run_as: NodeAssignmentRunAs | Unset = UNSET
    override_lane: bool | Unset = False

    def to_dict(self) -> dict[str, Any]:
        attended = self.attended

        assign_to = self.assign_to

        assign_to_users: list[str] | Unset = UNSET
        if not isinstance(self.assign_to_users, Unset):
            assign_to_users = self.assign_to_users

        assign_to_groups: list[str] | Unset = UNSET
        if not isinstance(self.assign_to_groups, Unset):
            assign_to_groups = self.assign_to_groups

        reassign_privileges: str | Unset = UNSET
        if not isinstance(self.reassign_privileges, Unset):
            reassign_privileges = self.reassign_privileges.value

        run_as: str | Unset = UNSET
        if not isinstance(self.run_as, Unset):
            run_as = self.run_as.value

        override_lane = self.override_lane

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if attended is not UNSET:
            field_dict["attended"] = attended
        if assign_to is not UNSET:
            field_dict["assignTo"] = assign_to
        if assign_to_users is not UNSET:
            field_dict["assignToUsers"] = assign_to_users
        if assign_to_groups is not UNSET:
            field_dict["assignToGroups"] = assign_to_groups
        if reassign_privileges is not UNSET:
            field_dict["reassignPrivileges"] = reassign_privileges
        if run_as is not UNSET:
            field_dict["runAs"] = run_as
        if override_lane is not UNSET:
            field_dict["overrideLane"] = override_lane

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        attended = d.pop("attended", UNSET)

        assign_to = d.pop("assignTo", UNSET)

        assign_to_users = cast(list[str], d.pop("assignToUsers", UNSET))

        assign_to_groups = cast(list[str], d.pop("assignToGroups", UNSET))

        _reassign_privileges = d.pop("reassignPrivileges", UNSET)
        reassign_privileges: NodeAssignmentReassignPrivileges | Unset
        if isinstance(_reassign_privileges, Unset):
            reassign_privileges = UNSET
        else:
            reassign_privileges = NodeAssignmentReassignPrivileges(_reassign_privileges)

        _run_as = d.pop("runAs", UNSET)
        run_as: NodeAssignmentRunAs | Unset
        if isinstance(_run_as, Unset):
            run_as = UNSET
        else:
            run_as = NodeAssignmentRunAs(_run_as)

        override_lane = d.pop("overrideLane", UNSET)

        node_assignment = cls(
            attended=attended,
            assign_to=assign_to,
            assign_to_users=assign_to_users,
            assign_to_groups=assign_to_groups,
            reassign_privileges=reassign_privileges,
            run_as=run_as,
            override_lane=override_lane,
        )

        return node_assignment
