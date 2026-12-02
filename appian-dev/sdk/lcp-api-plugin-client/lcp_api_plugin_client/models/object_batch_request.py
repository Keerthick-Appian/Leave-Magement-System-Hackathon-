from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.object_batch_request_include_sections_item import ObjectBatchRequestIncludeSectionsItem
from ..types import UNSET, Unset

T = TypeVar("T", bound="ObjectBatchRequest")


@_attrs_define
class ObjectBatchRequest:
    """A chunk of UUIDs to fetch definitions for.

    Attributes:
        uuids (list[str]): Between 1 and 500 object UUIDs, normally a slice of a manifest's `items`. Duplicates are
            collapsed. Preserving manifest order keeps a chunk mostly within one backend, which is what makes the bulk
            engine calls effective.

            An entry may also be a data type's qualified name, `{namespace}LocalName` — that is a data type's identity, and
            the manifest emits it in this field. Pass it through unchanged.
             Example: ['_a-0000e5bd-0e0e-8000-4d53-01ef9001ef90_6844', '9e9b5786-4cbc-4365-bb4e-c3b0db3b0140'].
        include_sections (list[ObjectBatchRequestIncludeSectionsItem] | Unset): Extra per-object data to return
            alongside each definition, as siblings of `object`. Omit for none. No section costs a request: `test-cases`
            costs one extra bulk engine call per chunk, the four record-type sections cost nothing at all because they are
            projections of a definition this endpoint already fetched, and `security` costs one engine call per object — the
            only section that scales with the chunk, and still far cheaper than the per-object route it replaces.

            A section is returned only for the types that have it — `test-cases` for expression rules and interfaces, the
            four record-type ones for record types, `security` for every type except a data type — and is absent from every
            other item in the same chunk, so a mixed batch may ask for all six. `relationships` is not offered: a record
            type's definition already carries it complete. A name this endpoint does not recognize is a `400`, not an
            ignored field.
             Example: ['test-cases'].
    """

    uuids: list[str]
    include_sections: list[ObjectBatchRequestIncludeSectionsItem] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        uuids = self.uuids

        include_sections: list[str] | Unset = UNSET
        if not isinstance(self.include_sections, Unset):
            include_sections = []
            for include_sections_item_data in self.include_sections:
                include_sections_item = include_sections_item_data.value
                include_sections.append(include_sections_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "uuids": uuids,
            }
        )
        if include_sections is not UNSET:
            field_dict["includeSections"] = include_sections

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        uuids = cast(list[str], d.pop("uuids"))

        _include_sections = d.pop("includeSections", UNSET)
        include_sections: list[ObjectBatchRequestIncludeSectionsItem] | Unset = UNSET
        if _include_sections is not UNSET:
            include_sections = []
            for include_sections_item_data in _include_sections:
                include_sections_item = ObjectBatchRequestIncludeSectionsItem(include_sections_item_data)

                include_sections.append(include_sections_item)

        object_batch_request = cls(
            uuids=uuids,
            include_sections=include_sections,
        )

        return object_batch_request
