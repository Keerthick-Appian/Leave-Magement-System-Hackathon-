from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="ReorderRecordViewsRequest")


@_attrs_define
class ReorderRecordViewsRequest:
    """
    Attributes:
        url_stubs (list[str]): Ordered list of all view urlStubs
        version_id (str | Unset): Current version ID for optimistic concurrency control
    """

    url_stubs: list[str]
    version_id: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        url_stubs = self.url_stubs

        version_id = self.version_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "urlStubs": url_stubs,
            }
        )
        if version_id is not UNSET:
            field_dict["versionId"] = version_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        url_stubs = cast(list[str], d.pop("urlStubs"))

        version_id = d.pop("versionId", UNSET)

        reorder_record_views_request = cls(
            url_stubs=url_stubs,
            version_id=version_id,
        )

        return reorder_record_views_request
