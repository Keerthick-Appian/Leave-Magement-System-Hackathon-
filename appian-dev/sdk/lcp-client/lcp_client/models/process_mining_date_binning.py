from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.process_mining_date_binning_date_type import ProcessMiningDateBinningDateType

T = TypeVar("T", bound="ProcessMiningDateBinning")


@_attrs_define
class ProcessMiningDateBinning:
    """
    Attributes:
        type_ (str):
        date_type (ProcessMiningDateBinningDateType):
        time_zone (str): IANA time zone (e.g. America/New_York)
    """

    type_: str
    date_type: ProcessMiningDateBinningDateType
    time_zone: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_

        date_type = self.date_type.value

        time_zone = self.time_zone

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
                "dateType": date_type,
                "timeZone": time_zone,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_ = d.pop("type")

        date_type = ProcessMiningDateBinningDateType(d.pop("dateType"))

        time_zone = d.pop("timeZone")

        process_mining_date_binning = cls(
            type_=type_,
            date_type=date_type,
            time_zone=time_zone,
        )

        process_mining_date_binning.additional_properties = d
        return process_mining_date_binning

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
