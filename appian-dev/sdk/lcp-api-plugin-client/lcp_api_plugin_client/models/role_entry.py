from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="RoleEntry")


@_attrs_define
class RoleEntry:
    """One role and who holds it. Used in both directions, and **null means different things on a read and on a write**.

    On a read the two direct lists are always present, empty rather than null. The two inherited lists are null when the
    reading did not ask for them — which the batch's `security` section does not, because inheritance costs an extra
    engine call per object — and empty when nothing is inherited. Those are different claims, and a client that stores
    security must not conflate them.

    On a write null leaves that side of the role as it is and an empty array clears it. So naming `groupUuids` alone
    changes the groups and leaves the direct user grants untouched, which is what lets a caller manage groups without
    knowing who holds the role individually.

        Attributes:
            role_name (str): The role's normalized name — see `getObjectSecurity` for which names each object type has. On a
                write, a name the type does not have is a `400`.
                 Example: viewer.
            group_uuids (list[str] | None | Unset): UUIDs of the groups holding this role directly. Always present on a
                read. On a write, null leaves the groups alone and `[]` removes all of them.

                Uuids rather than names because a group's name is neither unique nor stable, and Appian's own security read
                reports a display name that a write will not accept.
                 Example: ['_a-0000e5a3-1234-8000-9a01-011c48011c48_12345'].
            user_names (list[str] | None | Unset): Usernames holding this role directly, as distinct from holding it through
                a group. Always present on a read. On a write, null leaves them alone and `[]` revokes every direct user grant
                on this role — which is the only way to remove one.
                 Example: ['jane.doe'].
            inherited_group_uuids (list[str] | None | Unset): UUIDs of the groups that hold this role through the parent
                folder chain.

                Null means the reading did not measure inheritance, not that nothing is inherited; `[]` means it measured and
                found none. `GET /objects/{uuid}/security` measures it for content-backed objects (constant, expression rule,
                interface, document, folder, connected system, integration) and for a group, whose role map carries both sides
                at once. It does not for a process model, an application, a record type, a site, a portal or a web API, and the
                batch's `security` section does not for anything — a second engine call per object is the cost that section
                exists to avoid. All of those report null.

                Read-only — ignored on `PUT`, because the only way to change it is to change the parent.
            inherited_user_names (list[str] | None | Unset): Usernames that hold this role through the parent folder chain,
                on exactly the same terms as `inheritedGroupUuids`: null when the reading did not measure inheritance, `[]` when
                it measured and found none, read-only on `PUT`.
    """

    role_name: str
    group_uuids: list[str] | None | Unset = UNSET
    user_names: list[str] | None | Unset = UNSET
    inherited_group_uuids: list[str] | None | Unset = UNSET
    inherited_user_names: list[str] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        role_name = self.role_name

        group_uuids: list[str] | None | Unset
        if isinstance(self.group_uuids, Unset):
            group_uuids = UNSET
        elif isinstance(self.group_uuids, list):
            group_uuids = self.group_uuids

        else:
            group_uuids = self.group_uuids

        user_names: list[str] | None | Unset
        if isinstance(self.user_names, Unset):
            user_names = UNSET
        elif isinstance(self.user_names, list):
            user_names = self.user_names

        else:
            user_names = self.user_names

        inherited_group_uuids: list[str] | None | Unset
        if isinstance(self.inherited_group_uuids, Unset):
            inherited_group_uuids = UNSET
        elif isinstance(self.inherited_group_uuids, list):
            inherited_group_uuids = self.inherited_group_uuids

        else:
            inherited_group_uuids = self.inherited_group_uuids

        inherited_user_names: list[str] | None | Unset
        if isinstance(self.inherited_user_names, Unset):
            inherited_user_names = UNSET
        elif isinstance(self.inherited_user_names, list):
            inherited_user_names = self.inherited_user_names

        else:
            inherited_user_names = self.inherited_user_names

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "roleName": role_name,
            }
        )
        if group_uuids is not UNSET:
            field_dict["groupUuids"] = group_uuids
        if user_names is not UNSET:
            field_dict["userNames"] = user_names
        if inherited_group_uuids is not UNSET:
            field_dict["inheritedGroupUuids"] = inherited_group_uuids
        if inherited_user_names is not UNSET:
            field_dict["inheritedUserNames"] = inherited_user_names

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        role_name = d.pop("roleName")

        def _parse_group_uuids(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                group_uuids_type_0 = cast(list[str], data)

                return group_uuids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        group_uuids = _parse_group_uuids(d.pop("groupUuids", UNSET))

        def _parse_user_names(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                user_names_type_0 = cast(list[str], data)

                return user_names_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        user_names = _parse_user_names(d.pop("userNames", UNSET))

        def _parse_inherited_group_uuids(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                inherited_group_uuids_type_0 = cast(list[str], data)

                return inherited_group_uuids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        inherited_group_uuids = _parse_inherited_group_uuids(d.pop("inheritedGroupUuids", UNSET))

        def _parse_inherited_user_names(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                inherited_user_names_type_0 = cast(list[str], data)

                return inherited_user_names_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        inherited_user_names = _parse_inherited_user_names(d.pop("inheritedUserNames", UNSET))

        role_entry = cls(
            role_name=role_name,
            group_uuids=group_uuids,
            user_names=user_names,
            inherited_group_uuids=inherited_group_uuids,
            inherited_user_names=inherited_user_names,
        )

        return role_entry
