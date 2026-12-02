from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ProcessModelHistoryResponseDiagnosticsProcessIdsConsidered")


@_attrs_define
class ProcessModelHistoryResponseDiagnosticsProcessIdsConsidered:
    """The model's processes the engine reported in each history store, as a hint only. Both lists are gathered for one
    store each, `KAFKA_HISTORY` and `K_HISTORY`, so a process mid-migration appears in neither and two empty lists do
    **not** prove the model has no history. `locations` is the authoritative answer.

        Attributes:
            kafka (list[int] | Unset):
            k_engine (list[int] | Unset):
    """

    kafka: list[int] | Unset = UNSET
    k_engine: list[int] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        kafka: list[int] | Unset = UNSET
        if not isinstance(self.kafka, Unset):
            kafka = self.kafka

        k_engine: list[int] | Unset = UNSET
        if not isinstance(self.k_engine, Unset):
            k_engine = self.k_engine

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if kafka is not UNSET:
            field_dict["kafka"] = kafka
        if k_engine is not UNSET:
            field_dict["kEngine"] = k_engine

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kafka = cast(list[int], d.pop("kafka", UNSET))

        k_engine = cast(list[int], d.pop("kEngine", UNSET))

        process_model_history_response_diagnostics_process_ids_considered = cls(
            kafka=kafka,
            k_engine=k_engine,
        )

        process_model_history_response_diagnostics_process_ids_considered.additional_properties = d
        return process_model_history_response_diagnostics_process_ids_considered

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
