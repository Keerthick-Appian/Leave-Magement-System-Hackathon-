from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.complete_task_request_inputs_item import CompleteTaskRequestInputsItem


T = TypeVar("T", bound="CompleteTaskRequest")


@_attrs_define
class CompleteTaskRequest:
    """Request body for completing a task with optional input values.

    Attributes:
        inputs (list[CompleteTaskRequestInputsItem] | Unset): Input variable values to pass to the task for completion
    """

    inputs: list[CompleteTaskRequestInputsItem] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        inputs: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.inputs, Unset):
            inputs = []
            for inputs_item_data in self.inputs:
                inputs_item = inputs_item_data.to_dict()
                inputs.append(inputs_item)

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if inputs is not UNSET:
            field_dict["inputs"] = inputs

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.complete_task_request_inputs_item import CompleteTaskRequestInputsItem  # noqa: PLC0415

        d = dict(src_dict)
        _inputs = d.pop("inputs", UNSET)
        inputs: list[CompleteTaskRequestInputsItem] | Unset = UNSET
        if _inputs is not UNSET:
            inputs = []
            for inputs_item_data in _inputs:
                inputs_item = CompleteTaskRequestInputsItem.from_dict(inputs_item_data)

                inputs.append(inputs_item)

        complete_task_request = cls(
            inputs=inputs,
        )

        return complete_task_request
