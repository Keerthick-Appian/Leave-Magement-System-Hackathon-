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
        document_ids (list[int] | Unset): List of document IDs to search
        folder_ids (list[int] | Unset): List of folder IDs to search
        threshold (float | Unset): Minimum similarity score threshold Default: 0.0.
        recursive (bool | Unset): Whether to include documents from subfolders Default: False.
    """

    query: str
    document_ids: list[int] | Unset = UNSET
    folder_ids: list[int] | Unset = UNSET
    threshold: float | Unset = 0.0
    recursive: bool | Unset = False

    def to_dict(self) -> dict[str, Any]:
        query = self.query

        document_ids: list[int] | Unset = UNSET
        if not isinstance(self.document_ids, Unset):
            document_ids = self.document_ids

        folder_ids: list[int] | Unset = UNSET
        if not isinstance(self.folder_ids, Unset):
            folder_ids = self.folder_ids

        threshold = self.threshold

        recursive = self.recursive

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "query": query,
            }
        )
        if document_ids is not UNSET:
            field_dict["documentIds"] = document_ids
        if folder_ids is not UNSET:
            field_dict["folderIds"] = folder_ids
        if threshold is not UNSET:
            field_dict["threshold"] = threshold
        if recursive is not UNSET:
            field_dict["recursive"] = recursive

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        query = d.pop("query")

        document_ids = cast(list[int], d.pop("documentIds", UNSET))

        folder_ids = cast(list[int], d.pop("folderIds", UNSET))

        threshold = d.pop("threshold", UNSET)

        recursive = d.pop("recursive", UNSET)

        batch_semantic_search_request = cls(
            query=query,
            document_ids=document_ids,
            folder_ids=folder_ids,
            threshold=threshold,
            recursive=recursive,
        )

        return batch_semantic_search_request
