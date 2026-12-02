from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.process_mining_impact_factor_data import ProcessMiningImpactFactorData


T = TypeVar("T", bound="ProcessMiningInsight")


@_attrs_define
class ProcessMiningInsight:
    """
    Attributes:
        factors (list[ProcessMiningImpactFactorData]): Set of impact factors that together form this insight
    """

    factors: list[ProcessMiningImpactFactorData]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        factors = []
        for factors_item_data in self.factors:
            factors_item = factors_item_data.to_dict()
            factors.append(factors_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "factors": factors,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.process_mining_impact_factor_data import ProcessMiningImpactFactorData  # noqa: PLC0415

        d = dict(src_dict)
        factors = []
        _factors = d.pop("factors")
        for factors_item_data in _factors:
            factors_item = ProcessMiningImpactFactorData.from_dict(factors_item_data)

            factors.append(factors_item)

        process_mining_insight = cls(
            factors=factors,
        )

        process_mining_insight.additional_properties = d
        return process_mining_insight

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
