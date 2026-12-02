from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="DocumentContentZipRequest")


@_attrs_define
class DocumentContentZipRequest:
    """Which documents' bytes to stream, and how large a single document may be.

    A uuid this server cannot read does not fail the request: it becomes an `errors` row in
    the archive's `_manifest.json` and every other document still arrives.

        Attributes:
            uuids (list[str]): The documents to include, at most 500 per request. The cap is refused rather than
                truncated — a short archive is indistinguishable from an application with fewer
                documents in it — so a caller with more must split the list into chunks.
                 Example: ['_a-0000f028-eb98-8000-9ba6-011c48011c48_9523', '_a-0000f028-eb98-8000-9ba6-011c48011c48_9524'].
            max_bytes_per_document (int | Unset): Per-document byte ceiling. A document above it is reported in the
                manifest's `errors`
                with reason `too_large` and contributes no entry, so one large file cannot make the
                response unbounded. Defaults to 26214400 (25 MiB).
                 Default: 26214400. Example: 26214400.
    """

    uuids: list[str]
    max_bytes_per_document: int | Unset = 26214400

    def to_dict(self) -> dict[str, Any]:
        uuids = self.uuids

        max_bytes_per_document = self.max_bytes_per_document

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "uuids": uuids,
            }
        )
        if max_bytes_per_document is not UNSET:
            field_dict["maxBytesPerDocument"] = max_bytes_per_document

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        uuids = cast(list[str], d.pop("uuids"))

        max_bytes_per_document = d.pop("maxBytesPerDocument", UNSET)

        document_content_zip_request = cls(
            uuids=uuids,
            max_bytes_per_document=max_bytes_per_document,
        )

        return document_content_zip_request
