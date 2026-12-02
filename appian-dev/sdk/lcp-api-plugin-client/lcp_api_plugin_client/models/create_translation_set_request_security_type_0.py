from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.role_entry import RoleEntry


T = TypeVar("T", bound="CreateTranslationSetRequestSecurityType0")


@_attrs_define
class CreateTranslationSetRequestSecurityType0:
    """Optional role map to apply after creation (and after `appUuid`'s inherited security). Applied with the merge `PUT
    /objects/{uuid}/security` uses: each role named here replaces that role's groups, and a role not named keeps what it
    had. Valid roles are "administrator", "editor" and "viewer"; groups are named by uuid in `groupUuids`. A malformed
    value is refused before anything is created. If the set is created but the role map is refused (an unknown group,
    say), the error says so and names the set's uuid.

        Attributes:
            roles (list[RoleEntry] | Unset):
    """

    roles: list[RoleEntry] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        roles: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.roles, Unset):
            roles = []
            for roles_item_data in self.roles:
                roles_item = roles_item_data.to_dict()
                roles.append(roles_item)

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if roles is not UNSET:
            field_dict["roles"] = roles

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.role_entry import RoleEntry  # noqa: PLC0415

        d = dict(src_dict)
        _roles = d.pop("roles", UNSET)
        roles: list[RoleEntry] | Unset = UNSET
        if _roles is not UNSET:
            roles = []
            for roles_item_data in _roles:
                roles_item = RoleEntry.from_dict(roles_item_data)

                roles.append(roles_item)

        create_translation_set_request_security_type_0 = cls(
            roles=roles,
        )

        return create_translation_set_request_security_type_0
