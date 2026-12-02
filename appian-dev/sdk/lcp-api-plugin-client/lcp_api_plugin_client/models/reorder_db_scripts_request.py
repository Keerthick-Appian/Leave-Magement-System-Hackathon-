from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="ReorderDbScriptsRequest")


@_attrs_define
class ReorderDbScriptsRequest:
    """
    Attributes:
        script_doc_ids (list[int]): Complete list of script document IDs in the desired execution order.
    """

    script_doc_ids: list[int]

    def to_dict(self) -> dict[str, Any]:
        script_doc_ids = self.script_doc_ids

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "scriptDocIds": script_doc_ids,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        script_doc_ids = cast(list[int], d.pop("scriptDocIds"))

        reorder_db_scripts_request = cls(
            script_doc_ids=script_doc_ids,
        )

        return reorder_db_scripts_request
