from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="DocumentContent")


@_attrs_define
class DocumentContent:
    """Binary content of a document, base64-encoded for JSON transport.

    Attributes:
        file_content (str): Base64-encoded binary content of the document. Decode this to get the raw file bytes.
            Example: JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PA==.
        name (str): Document name including file extension. Example: report.zip.
        size (int): Size of the decoded file content in bytes. Example: 204800.
        extension (str | Unset): File extension without the dot (e.g., "pdf", "zip"). Empty string when the document has
            no extension. Example: zip.
    """

    file_content: str
    name: str
    size: int
    extension: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        file_content = self.file_content

        name = self.name

        size = self.size

        extension = self.extension

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "fileContent": file_content,
                "name": name,
                "size": size,
            }
        )
        if extension is not UNSET:
            field_dict["extension"] = extension

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        file_content = d.pop("fileContent")

        name = d.pop("name")

        size = d.pop("size")

        extension = d.pop("extension", UNSET)

        document_content = cls(
            file_content=file_content,
            name=name,
            size=size,
            extension=extension,
        )

        document_content.additional_properties = d
        return document_content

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
