from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.query_document_request_mode import QueryDocumentRequestMode
from ..types import UNSET, Unset

T = TypeVar("T", bound="QueryDocumentRequest")


@_attrs_define
class QueryDocumentRequest:
    """
    Attributes:
        prompt (str): NLP instruction to execute against the document (e.g., summarization, classification, entity
            extraction)
        mode (QueryDocumentRequestMode | Unset): Analysis mode. "text" (default) performs targeted analysis or
            extraction based on specific instructions such as summarization, classification, or entity extraction. "visual"
            evaluates both the text and visual elements of the document including layout, hierarchy, grouping, and flow —
            use for scanned or image-heavy documents where visual position defines meaning. "spreadsheet" performs
            structured data extraction from spreadsheet files. Default: QueryDocumentRequestMode.TEXT.
    """

    prompt: str
    mode: QueryDocumentRequestMode | Unset = QueryDocumentRequestMode.TEXT

    def to_dict(self) -> dict[str, Any]:
        prompt = self.prompt

        mode: str | Unset = UNSET
        if not isinstance(self.mode, Unset):
            mode = self.mode.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "prompt": prompt,
            }
        )
        if mode is not UNSET:
            field_dict["mode"] = mode

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        prompt = d.pop("prompt")

        _mode = d.pop("mode", UNSET)
        mode: QueryDocumentRequestMode | Unset
        if isinstance(_mode, Unset):
            mode = UNSET
        else:
            mode = QueryDocumentRequestMode(_mode)

        query_document_request = cls(
            prompt=prompt,
            mode=mode,
        )

        return query_document_request
