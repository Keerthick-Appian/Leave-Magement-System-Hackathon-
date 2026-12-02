from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.process_history_diagnostics import ProcessHistoryDiagnostics
    from ..models.process_history_response_result import ProcessHistoryResponseResult


T = TypeVar("T", bound="ProcessHistoryResponse")


@_attrs_define
class ProcessHistoryResponse:
    """One process's folded history, plus how the read went.

    Attributes:
        result (ProcessHistoryResponseResult | Unset):
        diagnostics (ProcessHistoryDiagnostics | Unset): How the read went. **Read this before concluding anything from
            a short `rows`** — an unavailable history and an empty one return the same rows.
    """

    result: ProcessHistoryResponseResult | Unset = UNSET
    diagnostics: ProcessHistoryDiagnostics | Unset = UNSET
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
        from ..models.process_history_diagnostics import ProcessHistoryDiagnostics  # noqa: PLC0415
        from ..models.process_history_response_result import ProcessHistoryResponseResult  # noqa: PLC0415

        d = dict(src_dict)
        _result = d.pop("result", UNSET)
        result: ProcessHistoryResponseResult | Unset
        if isinstance(_result, Unset):
            result = UNSET
        else:
            result = ProcessHistoryResponseResult.from_dict(_result)

        _diagnostics = d.pop("diagnostics", UNSET)
        diagnostics: ProcessHistoryDiagnostics | Unset
        if isinstance(_diagnostics, Unset):
            diagnostics = UNSET
        else:
            diagnostics = ProcessHistoryDiagnostics.from_dict(_diagnostics)

        process_history_response = cls(
            result=result,
            diagnostics=diagnostics,
        )

        process_history_response.additional_properties = d
        return process_history_response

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
