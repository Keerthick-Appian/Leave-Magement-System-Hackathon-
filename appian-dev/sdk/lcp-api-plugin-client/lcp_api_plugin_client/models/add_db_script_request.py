from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="AddDbScriptRequest")


@_attrs_define
class AddDbScriptRequest:
    """
    Attributes:
        name (str): Filename for the script, including a .sql or .ddl extension (e.g. 'create_tables.sql'). Any other
            extension is rejected, matching the upload field in Appian.
        content (str): Raw SQL content.
        order_index (int | Unset): 1-based execution position to insert at, matching what listPackageDbScripts reports.
            Defaults to appending at the end. Out-of-range values are clamped.
    """

    name: str
    content: str
    order_index: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        content = self.content

        order_index = self.order_index

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
                "content": content,
            }
        )
        if order_index is not UNSET:
            field_dict["orderIndex"] = order_index

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        content = d.pop("content")

        order_index = d.pop("orderIndex", UNSET)

        add_db_script_request = cls(
            name=name,
            content=content,
            order_index=order_index,
        )

        return add_db_script_request
