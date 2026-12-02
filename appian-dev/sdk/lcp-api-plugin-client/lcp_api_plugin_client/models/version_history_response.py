from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.version_history_entry import VersionHistoryEntry


T = TypeVar("T", bound="VersionHistoryResponse")


@_attrs_define
class VersionHistoryResponse:
    """Version history metadata for a design object, returned by GET /objects/{uuid}/versions.

    Attributes:
        uuid (str): UUID of the object whose history was queried
        type_ (str): Resolved design object type (e.g. EXPRESSION_RULE, INTERFACE, CONSTANT, RECORD_TYPE) Example:
            EXPRESSION_RULE.
        versions (list[VersionHistoryEntry]): One page of version entries, ordered newest first (current version first
            at offset 0).
        total (int): Total number of versions in the chain, across all pages — not the number of entries in this
            response. More pages remain when ``offset + len(versions) < total``.
             Example: 3.
        limit (int): Maximum entries per page that was applied to this request Example: 50.
        offset (int): Number of entries skipped before this page Example: 0.
    """

    uuid: str
    type_: str
    versions: list[VersionHistoryEntry]
    total: int
    limit: int
    offset: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        uuid = self.uuid

        type_ = self.type_

        versions = []
        for versions_item_data in self.versions:
            versions_item = versions_item_data.to_dict()
            versions.append(versions_item)

        total = self.total

        limit = self.limit

        offset = self.offset

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "uuid": uuid,
                "type": type_,
                "versions": versions,
                "total": total,
                "limit": limit,
                "offset": offset,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.version_history_entry import VersionHistoryEntry  # noqa: PLC0415

        d = dict(src_dict)
        uuid = d.pop("uuid")

        type_ = d.pop("type")

        versions = []
        _versions = d.pop("versions")
        for versions_item_data in _versions:
            versions_item = VersionHistoryEntry.from_dict(versions_item_data)

            versions.append(versions_item)

        total = d.pop("total")

        limit = d.pop("limit")

        offset = d.pop("offset")

        version_history_response = cls(
            uuid=uuid,
            type_=type_,
            versions=versions,
            total=total,
            limit=limit,
            offset=offset,
        )

        version_history_response.additional_properties = d
        return version_history_response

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
