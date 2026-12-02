from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.role_entry import RoleEntry


T = TypeVar("T", bound="SecurityResponse")


@_attrs_define
class SecurityResponse:
    """
    Attributes:
        object_type (str): Resolved object type, lower-cased (e.g. "record_type", "constant", "application"). `folder`
            is one of the three kinds the Content engine owns and `process_model_folder` is the fourth, whose role
            vocabulary is the process family's — see `getObjectSecurity` for which roles each type has.
        uuid (str):
        roles (list[RoleEntry]): Every role this object's type has, in the type's own report order, whether assigned or
            not — an unassigned role arrives with empty `groupUuids` and `userNames`. A role that is *absent* means the type
            does not have it, which is a different statement; see `getObjectSecurity` for the vocabulary per type.

            A role the object's stored map holds that this API has no name for is reported under the platform's own name, so
            that a reading can be written back whole.
        inherit_security (bool | Unset): Whether this object inherits security from its parent folder. True when
            inheritance is enabled, false when disabled. Absent for non-content objects (applications, record types, process
            models, sites, portals, groups).
        parent_folder_uuid (str | Unset): UUID of the parent folder for content-backed objects. Absent for non-content
            objects (applications, record types, process models, sites, portals, groups).
        default_role (str | Unset): The role that "All Other Users" (every authenticated user not in an explicit role)
            receives. Values: "no access", "viewer", "editor", "administrator". Present for content-backed objects
            (constants, expression rules, interfaces, integrations, connected systems, documents, folders), record types,
            sites, and data stores. Absent for object types where the concept does not apply (groups, process models,
            portals, web APIs).
    """

    object_type: str
    uuid: str
    roles: list[RoleEntry]
    inherit_security: bool | Unset = UNSET
    parent_folder_uuid: str | Unset = UNSET
    default_role: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_type = self.object_type

        uuid = self.uuid

        roles = []
        for roles_item_data in self.roles:
            roles_item = roles_item_data.to_dict()
            roles.append(roles_item)

        inherit_security = self.inherit_security

        parent_folder_uuid = self.parent_folder_uuid

        default_role = self.default_role

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "objectType": object_type,
                "uuid": uuid,
                "roles": roles,
            }
        )
        if inherit_security is not UNSET:
            field_dict["inheritSecurity"] = inherit_security
        if parent_folder_uuid is not UNSET:
            field_dict["parentFolderUuid"] = parent_folder_uuid
        if default_role is not UNSET:
            field_dict["defaultRole"] = default_role

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.role_entry import RoleEntry  # noqa: PLC0415

        d = dict(src_dict)
        object_type = d.pop("objectType")

        uuid = d.pop("uuid")

        roles = []
        _roles = d.pop("roles")
        for roles_item_data in _roles:
            roles_item = RoleEntry.from_dict(roles_item_data)

            roles.append(roles_item)

        inherit_security = d.pop("inheritSecurity", UNSET)

        parent_folder_uuid = d.pop("parentFolderUuid", UNSET)

        default_role = d.pop("defaultRole", UNSET)

        security_response = cls(
            object_type=object_type,
            uuid=uuid,
            roles=roles,
            inherit_security=inherit_security,
            parent_folder_uuid=parent_folder_uuid,
            default_role=default_role,
        )

        security_response.additional_properties = d
        return security_response

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
