from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.process_mining_attribute_value_metric import ProcessMiningAttributeValueMetric
    from ..models.process_mining_duration_metric import ProcessMiningDurationMetric
    from ..models.process_mining_end_date_metric import ProcessMiningEndDateMetric
    from ..models.process_mining_frequency_metric import ProcessMiningFrequencyMetric
    from ..models.process_mining_scope_activity import ProcessMiningScopeActivity
    from ..models.process_mining_scope_sequence import ProcessMiningScopeSequence
    from ..models.process_mining_scope_simple import ProcessMiningScopeSimple
    from ..models.process_mining_start_date_metric import ProcessMiningStartDateMetric


T = TypeVar("T", bound="ProcessMiningGenerateInsightsRequest")


@_attrs_define
class ProcessMiningGenerateInsightsRequest:
    """
    Attributes:
        scope (ProcessMiningScopeActivity | ProcessMiningScopeSequence | ProcessMiningScopeSimple):
        metric (ProcessMiningAttributeValueMetric | ProcessMiningDurationMetric | ProcessMiningEndDateMetric |
            ProcessMiningFrequencyMetric | ProcessMiningStartDateMetric):
        attribute_names_to_exclude (list[str] | Unset): Categorical attribute names to exclude from insight generation.
            Excluding attributes redirects the exploration algorithm to follow different branches, producing fundamentally
            different insights than simply filtering results after generation.
    """

    scope: ProcessMiningScopeActivity | ProcessMiningScopeSequence | ProcessMiningScopeSimple
    metric: (
        ProcessMiningAttributeValueMetric
        | ProcessMiningDurationMetric
        | ProcessMiningEndDateMetric
        | ProcessMiningFrequencyMetric
        | ProcessMiningStartDateMetric
    )
    attribute_names_to_exclude: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.process_mining_attribute_value_metric import ProcessMiningAttributeValueMetric  # noqa: PLC0415
        from ..models.process_mining_duration_metric import ProcessMiningDurationMetric  # noqa: PLC0415
        from ..models.process_mining_frequency_metric import ProcessMiningFrequencyMetric  # noqa: PLC0415
        from ..models.process_mining_scope_activity import ProcessMiningScopeActivity  # noqa: PLC0415
        from ..models.process_mining_scope_simple import ProcessMiningScopeSimple  # noqa: PLC0415
        from ..models.process_mining_start_date_metric import ProcessMiningStartDateMetric  # noqa: PLC0415

        scope: dict[str, Any]
        if isinstance(self.scope, ProcessMiningScopeSimple):
            scope = self.scope.to_dict()
        elif isinstance(self.scope, ProcessMiningScopeActivity):
            scope = self.scope.to_dict()
        else:
            scope = self.scope.to_dict()

        metric: dict[str, Any]
        if isinstance(self.metric, ProcessMiningFrequencyMetric):
            metric = self.metric.to_dict()
        elif isinstance(self.metric, ProcessMiningDurationMetric):
            metric = self.metric.to_dict()
        elif isinstance(self.metric, ProcessMiningAttributeValueMetric):
            metric = self.metric.to_dict()
        elif isinstance(self.metric, ProcessMiningStartDateMetric):
            metric = self.metric.to_dict()
        else:
            metric = self.metric.to_dict()

        attribute_names_to_exclude: list[str] | Unset = UNSET
        if not isinstance(self.attribute_names_to_exclude, Unset):
            attribute_names_to_exclude = self.attribute_names_to_exclude

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "scope": scope,
                "metric": metric,
            }
        )
        if attribute_names_to_exclude is not UNSET:
            field_dict["attributeNamesToExclude"] = attribute_names_to_exclude

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.process_mining_attribute_value_metric import ProcessMiningAttributeValueMetric  # noqa: PLC0415
        from ..models.process_mining_duration_metric import ProcessMiningDurationMetric  # noqa: PLC0415
        from ..models.process_mining_end_date_metric import ProcessMiningEndDateMetric  # noqa: PLC0415
        from ..models.process_mining_frequency_metric import ProcessMiningFrequencyMetric  # noqa: PLC0415
        from ..models.process_mining_scope_activity import ProcessMiningScopeActivity  # noqa: PLC0415
        from ..models.process_mining_scope_sequence import ProcessMiningScopeSequence  # noqa: PLC0415
        from ..models.process_mining_scope_simple import ProcessMiningScopeSimple  # noqa: PLC0415
        from ..models.process_mining_start_date_metric import ProcessMiningStartDateMetric  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_scope(
            data: object,
        ) -> ProcessMiningScopeActivity | ProcessMiningScopeSequence | ProcessMiningScopeSimple:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                scope_type_0 = ProcessMiningScopeSimple.from_dict(data)

                return scope_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                scope_type_1 = ProcessMiningScopeActivity.from_dict(data)

                return scope_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            scope_type_2 = ProcessMiningScopeSequence.from_dict(data)

            return scope_type_2

        scope = _parse_scope(d.pop("scope"))

        def _parse_metric(
            data: object,
        ) -> (
            ProcessMiningAttributeValueMetric
            | ProcessMiningDurationMetric
            | ProcessMiningEndDateMetric
            | ProcessMiningFrequencyMetric
            | ProcessMiningStartDateMetric
        ):
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                metric_type_0 = ProcessMiningFrequencyMetric.from_dict(data)

                return metric_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                metric_type_1 = ProcessMiningDurationMetric.from_dict(data)

                return metric_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                metric_type_2 = ProcessMiningAttributeValueMetric.from_dict(data)

                return metric_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                metric_type_3 = ProcessMiningStartDateMetric.from_dict(data)

                return metric_type_3
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            metric_type_4 = ProcessMiningEndDateMetric.from_dict(data)

            return metric_type_4

        metric = _parse_metric(d.pop("metric"))

        attribute_names_to_exclude = cast(list[str], d.pop("attributeNamesToExclude", UNSET))

        process_mining_generate_insights_request = cls(
            scope=scope,
            metric=metric,
            attribute_names_to_exclude=attribute_names_to_exclude,
        )

        process_mining_generate_insights_request.additional_properties = d
        return process_mining_generate_insights_request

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
