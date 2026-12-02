from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.process_model_history_response_diagnostics import ProcessModelHistoryResponseDiagnostics
    from ..models.process_model_history_response_result import ProcessModelHistoryResponseResult


T = TypeVar("T", bound="ProcessModelHistoryResponse")


@_attrs_define
class ProcessModelHistoryResponse:
    """The folded history of every process read from one model. `rows` interleaves them, so group by each row's `processId`
    before reading `order`.

        Attributes:
            result (ProcessModelHistoryResponseResult | Unset):
            diagnostics (ProcessModelHistoryResponseDiagnostics | Unset):
    """

    result: ProcessModelHistoryResponseResult | Unset = UNSET
    diagnostics: ProcessModelHistoryResponseDiagnostics | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        result: dict[str, Any] | Unset = UNSET
        if not isinstance(self.result, Unset):
            result = self.result.to_dict()

        diagnostics: dict[str, Any] | Unset = UNSET
        if not isinstance(self.diagnostics, Unset):
            diagnostics = self.diagnostics.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if result is not UNSET:
            field_dict["result"] = result
        if diagnostics is not UNSET:
            field_dict["diagnostics"] = diagnostics

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.process_model_history_response_diagnostics import ProcessModelHistoryResponseDiagnostics  # noqa: PLC0415
        from ..models.process_model_history_response_result import ProcessModelHistoryResponseResult  # noqa: PLC0415

        d = dict(src_dict)
        _result = d.pop("result", UNSET)
        result: ProcessModelHistoryResponseResult | Unset
        if isinstance(_result, Unset):
            result = UNSET
        else:
            result = ProcessModelHistoryResponseResult.from_dict(_result)

        _diagnostics = d.pop("diagnostics", UNSET)
        diagnostics: ProcessModelHistoryResponseDiagnostics | Unset
        if isinstance(_diagnostics, Unset):
            diagnostics = UNSET
        else:
            diagnostics = ProcessModelHistoryResponseDiagnostics.from_dict(_diagnostics)

        process_model_history_response = cls(
            result=result,
            diagnostics=diagnostics,
        )

        process_model_history_response.additional_properties = d
        return process_model_history_response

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
