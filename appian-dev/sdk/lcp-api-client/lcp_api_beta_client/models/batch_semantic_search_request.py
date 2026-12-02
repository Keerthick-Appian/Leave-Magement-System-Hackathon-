from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="BatchSemanticSearchRequest")


@_attrs_define
class BatchSemanticSearchRequest:
    """
    Attributes:
        query (str): Natural language search query
        document_uuids (list[str] | Unset): List of document Appian IDs to search
        folder_uuids (list[str] | Unset): List of folder Appian IDs to search
        threshold (float | Unset): Minimum similarity score threshold Default: 0.0.
        recursive (bool | Unset): Whether to include documents from subfolders Default: False.
    """

    query: str
    document_uuids: list[str] | Unset = UNSET
    folder_uuids: list[str] | Unset = UNSET
    threshold: float | Unset = 0.0
    recursive: bool | Unset = False

    def to_dict(self) -> dict[str, Any]:
        query = self.query

        document_uuids: list[str] | Unset = UNSET
        if not isinstance(self.document_uuids, Unset):
            document_uuids = self.document_uuids

        folder_uuids: list[str] | Unset = UNSET
        if not isinstance(self.folder_uuids, Unset):
            folder_uuids = self.folder_uuids

        threshold = self.threshold

        recursive = self.recursive

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "query": query,
            }
        )
        if document_uuids is not UNSET:
            field_dict["documentUuids"] = document_uuids
        if folder_uuids is not UNSET:
            field_dict["folderUuids"] = folder_uuids
        if threshold is not UNSET:
            field_dict["threshold"] = threshold
        if recursive is not UNSET:
            field_dict["recursive"] = recursive

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        query = d.pop("query")

        document_uuids = cast(list[str], d.pop("documentUuids", UNSET))

        folder_uuids = cast(list[str], d.pop("folderUuids", UNSET))

        threshold = d.pop("threshold", UNSET)

        recursive = d.pop("recursive", UNSET)

        batch_semantic_search_request = cls(
            query=query,
            document_uuids=document_uuids,
            folder_uuids=folder_uuids,
            threshold=threshold,
            recursive=recursive,
        )

        return batch_semantic_search_request
