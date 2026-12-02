from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.folder_folder_type import FolderFolderType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.rest_metadata import RestMetadata


T = TypeVar("T", bound="Folder")


@_attrs_define
class Folder:
    """Represents a folder in the Appian content management system.

    **Implementation**: Backed by FolderHandler.getFolder()

    **Folder Types**: Appian supports different folder types for organizing different kinds of content:
    - COMMUNITY: Container for Knowledge Centers, and the outermost folder in the content hierarchy
    - KNOWLEDGE_CENTER: Root container for document folders
    - DOCUMENT_FOLDER: Standard folder within a Knowledge Center for documents
    - RULES_FOLDER: Folder for expression rules, interfaces, and constants
    - PROCESS_MODEL_FOLDER: Folder for process models
    - UNKNOWN: Folder type cannot be determined

    **Note**: Path field is currently absent due to implementation limitations.

        Attributes:
            uuid (str): Unique identifier in standard UUID format Example: folder-uuid-123.
            name (str): Folder name Example: Reports.
            folder_type (FolderFolderType): Type of folder indicating its purpose and what it contains Example:
                DOCUMENT_FOLDER.
            description (str | Unset): Human-readable description. Settable on create and update; empty string when unset.
                Always absent for PROCESS_MODEL_FOLDER, which is not a Content object. Example: Quarterly and annual reporting
                artifacts..
            path (str | Unset): Full path to the folder (always absent - not yet implemented)
            created_at (datetime.datetime | Unset): When the folder was created. Renaming a folder or changing its
                description leaves this alone. Example: 2024-01-15T10:30:00Z.
            modified_at (datetime.datetime | Unset): When the folder was last modified. Example: 2024-01-20T14:45:00Z.
            parent_folder_uuid (str | Unset): UUID of the parent folder Example: parent-folder-uuid.
            field_rest (RestMetadata | Unset): Response metadata including the Designer URL for this object. Present on get,
                create, and update responses for design objects.
    """

    uuid: str
    name: str
    folder_type: FolderFolderType
    description: str | Unset = UNSET
    path: str | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    modified_at: datetime.datetime | Unset = UNSET
    parent_folder_uuid: str | Unset = UNSET
    field_rest: RestMetadata | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        uuid = self.uuid

        name = self.name

        folder_type = self.folder_type.value

        description = self.description

        path = self.path

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        modified_at: str | Unset = UNSET
        if not isinstance(self.modified_at, Unset):
            modified_at = self.modified_at.isoformat()

        parent_folder_uuid = self.parent_folder_uuid

        field_rest: dict[str, Any] | Unset = UNSET
        if not isinstance(self.field_rest, Unset):
            field_rest = self.field_rest.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "uuid": uuid,
                "name": name,
                "folderType": folder_type,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if path is not UNSET:
            field_dict["path"] = path
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if modified_at is not UNSET:
            field_dict["modifiedAt"] = modified_at
        if parent_folder_uuid is not UNSET:
            field_dict["parentFolderUuid"] = parent_folder_uuid
        if field_rest is not UNSET:
            field_dict["_rest"] = field_rest

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.rest_metadata import RestMetadata  # noqa: PLC0415

        d = dict(src_dict)
        uuid = d.pop("uuid")

        name = d.pop("name")

        folder_type = FolderFolderType(d.pop("folderType"))

        description = d.pop("description", UNSET)

        path = d.pop("path", UNSET)

        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at, Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)

        _modified_at = d.pop("modifiedAt", UNSET)
        modified_at: datetime.datetime | Unset
        if isinstance(_modified_at, Unset):
            modified_at = UNSET
        else:
            modified_at = datetime.datetime.fromisoformat(_modified_at)

        parent_folder_uuid = d.pop("parentFolderUuid", UNSET)

        _field_rest = d.pop("_rest", UNSET)
        field_rest: RestMetadata | Unset
        if isinstance(_field_rest, Unset):
            field_rest = UNSET
        else:
            field_rest = RestMetadata.from_dict(_field_rest)

        folder = cls(
            uuid=uuid,
            name=name,
            folder_type=folder_type,
            description=description,
            path=path,
            created_at=created_at,
            modified_at=modified_at,
            parent_folder_uuid=parent_folder_uuid,
            field_rest=field_rest,
        )

        folder.additional_properties = d
        return folder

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
