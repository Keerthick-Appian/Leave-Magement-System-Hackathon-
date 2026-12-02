from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.role_entry import RoleEntry


T = TypeVar("T", bound="SecurityUpdateRequest")


@_attrs_define
class SecurityUpdateRequest:
    """A change to an object's role map. **Only what the request names changes.** A role the `roles` array does not list
    keeps its groups and its users; within a listed role, a null side is left alone and an empty array clears it; an
    absent `inheritSecurity` leaves inheritance as it is. See `updateObjectSecurity` for why, and for the refusals.

        Attributes:
            roles (list[RoleEntry]): The roles to change. May be a subset — commonly a single role — or a whole role map
                read back from `GET`. A role listed twice is a `400`, since the two entries would be contradictory instructions.
                An empty array changes no role, which is how `inheritSecurity` is set on its own.
            inherit_security (bool | None | Unset): For content-backed objects (constants, expression rules, interfaces,
                decisions, integrations, connected systems, documents, folders), whether this object inherits security from its
                parent folder. **Omit to leave inheritance as it is** — there is no default, because defaulting it to `true`
                would silently re-enable inheritance on every object whose security a caller edited for any other reason.
                Ignored for non-content objects, which have no parent to inherit from.
    """

    roles: list[RoleEntry]
    inherit_security: bool | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        roles = []
        for roles_item_data in self.roles:
            roles_item = roles_item_data.to_dict()
            roles.append(roles_item)

        inherit_security: bool | None | Unset
        if isinstance(self.inherit_security, Unset):
            inherit_security = UNSET
        else:
            inherit_security = self.inherit_security

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "roles": roles,
            }
        )
        if inherit_security is not UNSET:
            field_dict["inheritSecurity"] = inherit_security

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.role_entry import RoleEntry  # noqa: PLC0415

        d = dict(src_dict)
        roles = []
        _roles = d.pop("roles")
        for roles_item_data in _roles:
            roles_item = RoleEntry.from_dict(roles_item_data)

            roles.append(roles_item)

        def _parse_inherit_security(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        inherit_security = _parse_inherit_security(d.pop("inheritSecurity", UNSET))

        security_update_request = cls(
            roles=roles,
            inherit_security=inherit_security,
        )

        return security_update_request
