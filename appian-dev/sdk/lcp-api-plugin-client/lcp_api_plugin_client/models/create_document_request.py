from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateDocumentRequest")


@_attrs_define
class CreateDocumentRequest:
    """Request body for uploading a new document

    Attributes:
        name (str): The document name including extension (max 255 characters) Example: Annual Report.pdf.
        parent_folder_uuid (str): The UUID of the parent document folder, a DOCUMENT_FOLDER inside a Knowledge Center. A
            Knowledge Center itself is refused, as Appian Designer only places documents in document folders. Example:
            550e8400-e29b-41d4-a716-446655440000.
        file_content (str): The file content encoded as base64 string Example:
            JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PC9UeXBlL....
        description (str | Unset): The document description (max 4000 characters, optional) Example: Annual financial
            report for 2024.
        extension (str | Unset): The file extension without dot (optional, auto-detected from the name's last dot if not
            provided). This is the only chance to set it — no other request accepts one, and neither a rename nor a content
            replacement changes it. Example: pdf.
        app_uuid (str | Unset): UUID of the application to add this document to (optional). When provided, the document
            is created and automatically added to the application with inherited security. Example: a1b2c3d4-e5f6-7890-abcd-
            ef1234567890.
    """

    name: str
    parent_folder_uuid: str
    file_content: str
    description: str | Unset = UNSET
    extension: str | Unset = UNSET
    app_uuid: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        parent_folder_uuid = self.parent_folder_uuid

        file_content = self.file_content

        description = self.description

        extension = self.extension

        app_uuid = self.app_uuid

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
                "parentFolderUuid": parent_folder_uuid,
                "fileContent": file_content,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if extension is not UNSET:
            field_dict["extension"] = extension
        if app_uuid is not UNSET:
            field_dict["appUuid"] = app_uuid

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        parent_folder_uuid = d.pop("parentFolderUuid")

        file_content = d.pop("fileContent")

        description = d.pop("description", UNSET)

        extension = d.pop("extension", UNSET)

        app_uuid = d.pop("appUuid", UNSET)

        create_document_request = cls(
            name=name,
            parent_folder_uuid=parent_folder_uuid,
            file_content=file_content,
            description=description,
            extension=extension,
            app_uuid=app_uuid,
        )

        return create_document_request
