from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.design_object_search_result_object_type import DesignObjectSearchResultObjectType
from ..types import UNSET, Unset

T = TypeVar("T", bound="DesignObjectSearchResult")


@_attrs_define
class DesignObjectSearchResult:
    """
    Attributes:
        appian_id (str): Appian-specific identifier of the matching design object.
        object_type (DesignObjectSearchResultObjectType): The type of design object.
        similarity_score (float | Unset): Semantic similarity score between 0 and 1. Populated for semantic search.
    """

    appian_id: str
    object_type: DesignObjectSearchResultObjectType
    similarity_score: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        appian_id = self.appian_id

        object_type = self.object_type.value

        similarity_score = self.similarity_score

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "appianId": appian_id,
                "objectType": object_type,
            }
        )
        if similarity_score is not UNSET:
            field_dict["similarityScore"] = similarity_score

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        appian_id = d.pop("appianId")

        object_type = DesignObjectSearchResultObjectType(d.pop("objectType"))

        similarity_score = d.pop("similarityScore", UNSET)

        design_object_search_result = cls(
            appian_id=appian_id,
            object_type=object_type,
            similarity_score=similarity_score,
        )

        design_object_search_result.additional_properties = d
        return design_object_search_result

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
