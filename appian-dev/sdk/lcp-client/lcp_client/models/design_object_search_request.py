from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.design_object_search_request_object_type import DesignObjectSearchRequestObjectType
from ..models.design_object_search_request_search_type import DesignObjectSearchRequestSearchType
from ..types import UNSET, Unset

T = TypeVar("T", bound="DesignObjectSearchRequest")


@_attrs_define
class DesignObjectSearchRequest:
    """
    Attributes:
        query (str): Natural language search query describing the design objects you are looking for.
        object_type (DesignObjectSearchRequestObjectType): The type of design object to search.
        search_type (DesignObjectSearchRequestSearchType): The search mechanism to use.
        threshold (float | Unset): Minimum similarity score threshold. Only results with a score at or above this value
            are returned. Default: 0.6.
        offset (int | Unset): Zero-based index of the first result to return. Default: 0.
        limit (int | Unset): Maximum number of results to return per page. Default: 50.
    """

    query: str
    object_type: DesignObjectSearchRequestObjectType
    search_type: DesignObjectSearchRequestSearchType
    threshold: float | Unset = 0.6
    offset: int | Unset = 0
    limit: int | Unset = 50

    def to_dict(self) -> dict[str, Any]:
        query = self.query

        object_type = self.object_type.value

        search_type = self.search_type.value

        threshold = self.threshold

        offset = self.offset

        limit = self.limit

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "query": query,
                "objectType": object_type,
                "searchType": search_type,
            }
        )
        if threshold is not UNSET:
            field_dict["threshold"] = threshold
        if offset is not UNSET:
            field_dict["offset"] = offset
        if limit is not UNSET:
            field_dict["limit"] = limit

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        query = d.pop("query")

        object_type = DesignObjectSearchRequestObjectType(d.pop("objectType"))

        search_type = DesignObjectSearchRequestSearchType(d.pop("searchType"))

        threshold = d.pop("threshold", UNSET)

        offset = d.pop("offset", UNSET)

        limit = d.pop("limit", UNSET)

        design_object_search_request = cls(
            query=query,
            object_type=object_type,
            search_type=search_type,
            threshold=threshold,
            offset=offset,
            limit=limit,
        )

        return design_object_search_request
