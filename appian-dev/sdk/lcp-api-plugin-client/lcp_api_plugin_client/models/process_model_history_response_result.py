from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.process_history_row import ProcessHistoryRow


T = TypeVar("T", bound="ProcessModelHistoryResponseResult")


@_attrs_define
class ProcessModelHistoryResponseResult:
    """
    Attributes:
        process_model_uuid (str | Unset):
        rows (list[ProcessHistoryRow] | Unset):
        process_ids (list[int] | Unset): The processes that actually contributed a row. A process in the request's
            `processIds` but missing here contributed nothing — check its entry in `diagnostics.locations` before reading
            that as an empty run.
    """

    process_model_uuid: str | Unset = UNSET
    rows: list[ProcessHistoryRow] | Unset = UNSET
    process_ids: list[int] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        process_model_uuid = self.process_model_uuid

        rows: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.rows, Unset):
            rows = []
            for rows_item_data in self.rows:
                rows_item = rows_item_data.to_dict()
                rows.append(rows_item)

        process_ids: list[int] | Unset = UNSET
        if not isinstance(self.process_ids, Unset):
            process_ids = self.process_ids

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if process_model_uuid is not UNSET:
            field_dict["processModelUuid"] = process_model_uuid
        if rows is not UNSET:
            field_dict["rows"] = rows
        if process_ids is not UNSET:
            field_dict["processIds"] = process_ids

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.process_history_row import ProcessHistoryRow  # noqa: PLC0415

        d = dict(src_dict)
        process_model_uuid = d.pop("processModelUuid", UNSET)

        _rows = d.pop("rows", UNSET)
        rows: list[ProcessHistoryRow] | Unset = UNSET
        if _rows is not UNSET:
            rows = []
            for rows_item_data in _rows:
                rows_item = ProcessHistoryRow.from_dict(rows_item_data)

                rows.append(rows_item)

        process_ids = cast(list[int], d.pop("processIds", UNSET))

        process_model_history_response_result = cls(
            process_model_uuid=process_model_uuid,
            rows=rows,
            process_ids=process_ids,
        )

        process_model_history_response_result.additional_properties = d
        return process_model_history_response_result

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
