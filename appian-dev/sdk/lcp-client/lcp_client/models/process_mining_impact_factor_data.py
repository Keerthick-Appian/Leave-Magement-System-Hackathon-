from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.process_mining_activity_factor import ProcessMiningActivityFactor
    from ..models.process_mining_categorical_factor import ProcessMiningCategoricalFactor
    from ..models.process_mining_follower_factor import ProcessMiningFollowerFactor
    from ..models.process_mining_impact_factor_data_additional_metrics import (
        ProcessMiningImpactFactorDataAdditionalMetrics,
    )


T = TypeVar("T", bound="ProcessMiningImpactFactorData")


@_attrs_define
class ProcessMiningImpactFactorData:
    """
    Attributes:
        impact_factor (ProcessMiningActivityFactor | ProcessMiningCategoricalFactor | ProcessMiningFollowerFactor): What
            is causing the impact (attribute value, sequence, or activity)
        impact_score (float): Quantified impact of this factor on the KPI. Calculated as:
            (metric for cases with factor - baseline metric) * count of cases with factor
        count (int): Number of cases/data points with this factor
        metric (float): Raw KPI value for cases with this factor
        additional_metrics (ProcessMiningImpactFactorDataAdditionalMetrics | Unset): Additional context metrics
    """

    impact_factor: ProcessMiningActivityFactor | ProcessMiningCategoricalFactor | ProcessMiningFollowerFactor
    impact_score: float
    count: int
    metric: float
    additional_metrics: ProcessMiningImpactFactorDataAdditionalMetrics | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.process_mining_categorical_factor import ProcessMiningCategoricalFactor  # noqa: PLC0415
        from ..models.process_mining_follower_factor import ProcessMiningFollowerFactor  # noqa: PLC0415

        impact_factor: dict[str, Any]
        if isinstance(self.impact_factor, ProcessMiningCategoricalFactor):
            impact_factor = self.impact_factor.to_dict()
        elif isinstance(self.impact_factor, ProcessMiningFollowerFactor):
            impact_factor = self.impact_factor.to_dict()
        else:
            impact_factor = self.impact_factor.to_dict()

        impact_score = self.impact_score

        count = self.count

        metric = self.metric

        additional_metrics: dict[str, Any] | Unset = UNSET
        if not isinstance(self.additional_metrics, Unset):
            additional_metrics = self.additional_metrics.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "impactFactor": impact_factor,
                "impactScore": impact_score,
                "count": count,
                "metric": metric,
            }
        )
        if additional_metrics is not UNSET:
            field_dict["additionalMetrics"] = additional_metrics

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.process_mining_activity_factor import ProcessMiningActivityFactor  # noqa: PLC0415
        from ..models.process_mining_categorical_factor import ProcessMiningCategoricalFactor  # noqa: PLC0415
        from ..models.process_mining_follower_factor import ProcessMiningFollowerFactor  # noqa: PLC0415
        from ..models.process_mining_impact_factor_data_additional_metrics import (
            ProcessMiningImpactFactorDataAdditionalMetrics,  # noqa: PLC0415
        )

        d = dict(src_dict)

        def _parse_impact_factor(
            data: object,
        ) -> ProcessMiningActivityFactor | ProcessMiningCategoricalFactor | ProcessMiningFollowerFactor:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                impact_factor_type_0 = ProcessMiningCategoricalFactor.from_dict(data)

                return impact_factor_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                impact_factor_type_1 = ProcessMiningFollowerFactor.from_dict(data)

                return impact_factor_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            impact_factor_type_2 = ProcessMiningActivityFactor.from_dict(data)

            return impact_factor_type_2

        impact_factor = _parse_impact_factor(d.pop("impactFactor"))

        impact_score = d.pop("impactScore")

        count = d.pop("count")

        metric = d.pop("metric")

        _additional_metrics = d.pop("additionalMetrics", UNSET)
        additional_metrics: ProcessMiningImpactFactorDataAdditionalMetrics | Unset
        if isinstance(_additional_metrics, Unset):
            additional_metrics = UNSET
        else:
            additional_metrics = ProcessMiningImpactFactorDataAdditionalMetrics.from_dict(_additional_metrics)

        process_mining_impact_factor_data = cls(
            impact_factor=impact_factor,
            impact_score=impact_score,
            count=count,
            metric=metric,
            additional_metrics=additional_metrics,
        )

        process_mining_impact_factor_data.additional_properties = d
        return process_mining_impact_factor_data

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
