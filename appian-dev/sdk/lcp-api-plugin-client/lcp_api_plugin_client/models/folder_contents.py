from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.document import Document
    from ..models.folder import Folder
    from ..models.rule_folder_object import RuleFolderObject


T = TypeVar("T", bound="FolderContents")


@_attrs_define
class FolderContents:
    """Contains the immediate children (documents and subfolders) of a folder.

    **Implementation**: Backed by FolderHandler.listFolderContents()

    Both arrays are sorted alphabetically by name.

        Attributes:
            documents (list[Document]): Documents in the folder (sorted alphabetically)
            folders (list[Folder]): Subfolders in the folder (sorted alphabetically)
            objects (list[RuleFolderObject]): Design objects stored in the folder (interfaces, expression rules, constants,
                decisions, integrations), sorted alphabetically.
    """

    documents: list[Document]
    folders: list[Folder]
    objects: list[RuleFolderObject]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        documents = []
        for documents_item_data in self.documents:
            documents_item = documents_item_data.to_dict()
            documents.append(documents_item)

        folders = []
        for folders_item_data in self.folders:
            folders_item = folders_item_data.to_dict()
            folders.append(folders_item)

        objects = []
        for objects_item_data in self.objects:
            objects_item = objects_item_data.to_dict()
            objects.append(objects_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "documents": documents,
                "folders": folders,
                "objects": objects,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.document import Document  # noqa: PLC0415
        from ..models.folder import Folder  # noqa: PLC0415
        from ..models.rule_folder_object import RuleFolderObject  # noqa: PLC0415

        d = dict(src_dict)
        documents = []
        _documents = d.pop("documents")
        for documents_item_data in _documents:
            documents_item = Document.from_dict(documents_item_data)

            documents.append(documents_item)

        folders = []
        _folders = d.pop("folders")
        for folders_item_data in _folders:
            folders_item = Folder.from_dict(folders_item_data)

            folders.append(folders_item)

        objects = []
        _objects = d.pop("objects")
        for objects_item_data in _objects:
            objects_item = RuleFolderObject.from_dict(objects_item_data)

            objects.append(objects_item)

        folder_contents = cls(
            documents=documents,
            folders=folders,
            objects=objects,
        )

        folder_contents.additional_properties = d
        return folder_contents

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
