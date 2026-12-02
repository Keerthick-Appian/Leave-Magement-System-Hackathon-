from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.process_history_row import ProcessHistoryRow


T = TypeVar("T", bound="ProcessHistoryResponseResult")


@_attrs_define
class ProcessHistoryResponseResult:
    """
    Attributes:
        process_id (int | Unset):
        rows (list[ProcessHistoryRow] | Unset):
    """

    process_id: int | Unset = UNSET
    rows: list[ProcessHistoryRow] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        process_id = self.process_id

        rows: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.rows, Unset):
            rows = []
            for rows_item_data in self.rows:
                rows_item = rows_item_data.to_dict()
                rows.append(rows_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if process_id is not UNSET:
            field_dict["processId"] = process_id
        if rows is not UNSET:
            field_dict["rows"] = rows

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.process_history_row import ProcessHistoryRow  # noqa: PLC0415

        d = dict(src_dict)
        process_id = d.pop("processId", UNSET)

        _rows = d.pop("rows", UNSET)
        rows: list[ProcessHistoryRow] | Unset = UNSET
        if _rows is not UNSET:
            rows = []
            for rows_item_data in _rows:
                rows_item = ProcessHistoryRow.from_dict(rows_item_data)

                rows.append(rows_item)

        process_history_response_result = cls(
            process_id=process_id,
            rows=rows,
        )

        process_history_response_result.additional_properties = d
        return process_history_response_result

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
