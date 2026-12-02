from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="ReplaceDocumentContentRequest")


@_attrs_define
class ReplaceDocumentContentRequest:
    """Request body for replacing a document's file content

    Attributes:
        file_content (str): The new file content encoded as base64 string Example:
            JVBERi0xLjQKJeLjz9MKMSAwIG9iago8PC9UeXBlL....
    """

    file_content: str

    def to_dict(self) -> dict[str, Any]:
        file_content = self.file_content

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "fileContent": file_content,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        file_content = d.pop("fileContent")

        replace_document_content_request = cls(
            file_content=file_content,
        )

        return replace_document_content_request
