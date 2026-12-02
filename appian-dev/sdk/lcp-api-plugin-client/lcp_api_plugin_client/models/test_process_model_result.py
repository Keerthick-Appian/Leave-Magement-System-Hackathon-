from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.test_process_model_result_status import TestProcessModelResultStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.test_process_model_result_process_variables import TestProcessModelResultProcessVariables


T = TypeVar("T", bound="TestProcessModelResult")


@_attrs_define
class TestProcessModelResult:
    """Process execution result.

    Attributes:
        process_id (int | Unset): Runtime process instance ID
        status (TestProcessModelResultStatus | Unset): Process status: ACTIVE, COMPLETED, PAUSED, CANCELLED, or
            PAUSED_BY_EXCEPTION
        process_variables (TestProcessModelResultProcessVariables | Unset): Map of process variable names to their final
            values
    """

    process_id: int | Unset = UNSET
    status: TestProcessModelResultStatus | Unset = UNSET
    process_variables: TestProcessModelResultProcessVariables | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        process_id = self.process_id

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        process_variables: dict[str, Any] | Unset = UNSET
        if not isinstance(self.process_variables, Unset):
            process_variables = self.process_variables.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if process_id is not UNSET:
            field_dict["processId"] = process_id
        if status is not UNSET:
            field_dict["status"] = status
        if process_variables is not UNSET:
            field_dict["processVariables"] = process_variables

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.test_process_model_result_process_variables import TestProcessModelResultProcessVariables  # noqa: PLC0415

        d = dict(src_dict)
        process_id = d.pop("processId", UNSET)

        _status = d.pop("status", UNSET)
        status: TestProcessModelResultStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = TestProcessModelResultStatus(_status)

        _process_variables = d.pop("processVariables", UNSET)
        process_variables: TestProcessModelResultProcessVariables | Unset
        if isinstance(_process_variables, Unset):
            process_variables = UNSET
        else:
            process_variables = TestProcessModelResultProcessVariables.from_dict(_process_variables)

        test_process_model_result = cls(
            process_id=process_id,
            status=status,
            process_variables=process_variables,
        )

        test_process_model_result.additional_properties = d
        return test_process_model_result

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
