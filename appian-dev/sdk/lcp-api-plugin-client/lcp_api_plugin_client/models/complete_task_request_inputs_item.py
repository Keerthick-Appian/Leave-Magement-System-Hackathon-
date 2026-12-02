from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="CompleteTaskRequestInputsItem")


@_attrs_define
class CompleteTaskRequestInputsItem:
    """
    Attributes:
        name (str): Name of the input variable
        value (Any | Unset): Value to set for the input variable
    """

    name: str
    value: Any | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        value = self.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
            }
        )
        if value is not UNSET:
            field_dict["value"] = value

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        value = d.pop("value", UNSET)

        complete_task_request_inputs_item = cls(
            name=name,
            value=value,
        )

        return complete_task_request_inputs_item
