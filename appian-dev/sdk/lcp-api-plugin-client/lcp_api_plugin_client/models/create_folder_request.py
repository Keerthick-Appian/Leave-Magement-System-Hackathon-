from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.create_folder_request_folder_type import CreateFolderRequestFolderType
from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateFolderRequest")


@_attrs_define
class CreateFolderRequest:
    """Request body for creating a new folder

    Attributes:
        name (str): The folder name (max 1200 characters) Example: 2024 Reports.
        description (str | Unset): The folder description (max 12000 characters, optional) Example: Annual reports for
            2024.
        parent_folder_uuid (str | Unset): The UUID of the parent folder, which determines the folder's type. Required
            for a document folder (which must live in a Knowledge Center or another document folder). Omit it to create a
            top-level RULES_FOLDER or PROCESS_MODEL_FOLDER — the folder is placed at the system rules root or process-model
            root, which has no user-visible UUID (the same result as creating a top-level folder in the Designer). appUuid,
            if given, only adds the created folder to that application; it does not change where the folder lives. When
            omitted, folderType is required. If both are given, folderType must match the type the parent implies, or the
            request is rejected. Example: 550e8400-e29b-41d4-a716-446655440000.
        app_uuid (str | Unset): UUID of the application to add this folder to (optional). When provided, the folder is
            created and automatically added to the application with inherited security. Example: a1b2c3d4-e5f6-7890-abcd-
            ef1234567890.
        folder_type (CreateFolderRequestFolderType | Unset): The folder type. Optional when a parentFolderUuid is given
            — the type is taken from the parent, and if folderType is also supplied it must match the parent's type or the
            request is rejected. Required when parentFolderUuid is omitted (creating a top-level folder): only RULES_FOLDER
            and PROCESS_MODEL_FOLDER may be created at the top level, since a DOCUMENT_FOLDER always requires a parent.
            Example: RULES_FOLDER.
    """

    name: str
    description: str | Unset = UNSET
    parent_folder_uuid: str | Unset = UNSET
    app_uuid: str | Unset = UNSET
    folder_type: CreateFolderRequestFolderType | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        description = self.description

        parent_folder_uuid = self.parent_folder_uuid

        app_uuid = self.app_uuid

        folder_type: str | Unset = UNSET
        if not isinstance(self.folder_type, Unset):
            folder_type = self.folder_type.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if parent_folder_uuid is not UNSET:
            field_dict["parentFolderUuid"] = parent_folder_uuid
        if app_uuid is not UNSET:
            field_dict["appUuid"] = app_uuid
        if folder_type is not UNSET:
            field_dict["folderType"] = folder_type

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        description = d.pop("description", UNSET)

        parent_folder_uuid = d.pop("parentFolderUuid", UNSET)

        app_uuid = d.pop("appUuid", UNSET)

        _folder_type = d.pop("folderType", UNSET)
        folder_type: CreateFolderRequestFolderType | Unset
        if isinstance(_folder_type, Unset):
            folder_type = UNSET
        else:
            folder_type = CreateFolderRequestFolderType(_folder_type)

        create_folder_request = cls(
            name=name,
            description=description,
            parent_folder_uuid=parent_folder_uuid,
            app_uuid=app_uuid,
            folder_type=folder_type,
        )

        return create_folder_request
