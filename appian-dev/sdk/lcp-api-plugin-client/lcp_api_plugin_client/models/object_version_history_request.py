from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="ObjectVersionHistoryRequest")


@_attrs_define
class ObjectVersionHistoryRequest:
    """The UUIDs of objects a manifest diff flagged as changed.

    Attributes:
        uuids (list[str]): Between 1 and 100 object UUIDs. Duplicates are collapsed. This should be the *changed* subset
            of a manifest, not a whole application.
             Example: ['_a-0000e5bd-0e0e-8000-4d53-01ef9001ef90_6844', '79d2df01-9a12-457f-a279-913ddffb7a43'].
    """

    uuids: list[str]

    def to_dict(self) -> dict[str, Any]:
        uuids = self.uuids

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "uuids": uuids,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        uuids = cast(list[str], d.pop("uuids"))

        object_version_history_request = cls(
            uuids=uuids,
        )

        return object_version_history_request
