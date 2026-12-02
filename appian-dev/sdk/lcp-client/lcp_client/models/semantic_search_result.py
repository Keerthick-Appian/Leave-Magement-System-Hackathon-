from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.semantic_search_result_metadata_type_0 import SemanticSearchResultMetadataType0


T = TypeVar("T", bound="SemanticSearchResult")


@_attrs_define
class SemanticSearchResult:
    """
    Attributes:
        text (str | Unset): Matched text passage
        document_id (int | Unset): ID of the source document
        page_number (int | None | Unset):
        score (float | Unset): Relevance score
        metadata (None | SemanticSearchResultMetadataType0 | Unset):
    """

    text: str | Unset = UNSET
    document_id: int | Unset = UNSET
    page_number: int | None | Unset = UNSET
    score: float | Unset = UNSET
    metadata: None | SemanticSearchResultMetadataType0 | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.semantic_search_result_metadata_type_0 import SemanticSearchResultMetadataType0  # noqa: PLC0415

        text = self.text

        document_id = self.document_id

        page_number: int | None | Unset
        if isinstance(self.page_number, Unset):
            page_number = UNSET
        else:
            page_number = self.page_number

        score = self.score

        metadata: dict[str, Any] | None | Unset
        if isinstance(self.metadata, Unset):
            metadata = UNSET
        elif isinstance(self.metadata, SemanticSearchResultMetadataType0):
            metadata = self.metadata.to_dict()
        else:
            metadata = self.metadata

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if text is not UNSET:
            field_dict["text"] = text
        if document_id is not UNSET:
            field_dict["documentId"] = document_id
        if page_number is not UNSET:
            field_dict["pageNumber"] = page_number
        if score is not UNSET:
            field_dict["score"] = score
        if metadata is not UNSET:
            field_dict["metadata"] = metadata

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.semantic_search_result_metadata_type_0 import SemanticSearchResultMetadataType0  # noqa: PLC0415

        d = dict(src_dict)
        text = d.pop("text", UNSET)

        document_id = d.pop("documentId", UNSET)

        def _parse_page_number(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        page_number = _parse_page_number(d.pop("pageNumber", UNSET))

        score = d.pop("score", UNSET)

        def _parse_metadata(data: object) -> None | SemanticSearchResultMetadataType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                metadata_type_0 = SemanticSearchResultMetadataType0.from_dict(data)

                return metadata_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SemanticSearchResultMetadataType0 | Unset, data)

        metadata = _parse_metadata(d.pop("metadata", UNSET))

        semantic_search_result = cls(
            text=text,
            document_id=document_id,
            page_number=page_number,
            score=score,
            metadata=metadata,
        )

        semantic_search_result.additional_properties = d
        return semantic_search_result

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
