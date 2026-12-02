from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.process_mining_aggregation_options import ProcessMiningAggregationOptions
    from ..models.process_mining_attribute_binning import ProcessMiningAttributeBinning
    from ..models.process_mining_attribute_value_metric import ProcessMiningAttributeValueMetric
    from ..models.process_mining_by_activity_binning import ProcessMiningByActivityBinning
    from ..models.process_mining_date_binning import ProcessMiningDateBinning
    from ..models.process_mining_duration_metric import ProcessMiningDurationMetric
    from ..models.process_mining_end_date_metric import ProcessMiningEndDateMetric
    from ..models.process_mining_filter_set import ProcessMiningFilterSet
    from ..models.process_mining_follower_occurrence_metric import ProcessMiningFollowerOccurrenceMetric
    from ..models.process_mining_frequency_metric import ProcessMiningFrequencyMetric
    from ..models.process_mining_scope_activity import ProcessMiningScopeActivity
    from ..models.process_mining_scope_all_sequences import ProcessMiningScopeAllSequences
    from ..models.process_mining_scope_sequence import ProcessMiningScopeSequence
    from ..models.process_mining_scope_simple import ProcessMiningScopeSimple
    from ..models.process_mining_simple_binning import ProcessMiningSimpleBinning
    from ..models.process_mining_start_date_metric import ProcessMiningStartDateMetric


T = TypeVar("T", bound="ProcessMiningAggregationQuery")


@_attrs_define
class ProcessMiningAggregationQuery:
    """
    Attributes:
        scope (ProcessMiningScopeActivity | ProcessMiningScopeAllSequences | ProcessMiningScopeSequence |
            ProcessMiningScopeSimple):
        metrics (list[ProcessMiningAttributeValueMetric | ProcessMiningDurationMetric | ProcessMiningEndDateMetric |
            ProcessMiningFollowerOccurrenceMetric | ProcessMiningFrequencyMetric | ProcessMiningStartDateMetric]):
        grouping (ProcessMiningAttributeBinning | ProcessMiningByActivityBinning | ProcessMiningDateBinning |
            ProcessMiningSimpleBinning | Unset):
        secondary_grouping (ProcessMiningAttributeBinning | ProcessMiningByActivityBinning | ProcessMiningDateBinning |
            ProcessMiningSimpleBinning | Unset):
        options (ProcessMiningAggregationOptions | Unset):
        filters (ProcessMiningFilterSet | Unset): Set of filters for Cases, Events, and Followers
    """

    scope: (
        ProcessMiningScopeActivity
        | ProcessMiningScopeAllSequences
        | ProcessMiningScopeSequence
        | ProcessMiningScopeSimple
    )
    metrics: list[
        ProcessMiningAttributeValueMetric
        | ProcessMiningDurationMetric
        | ProcessMiningEndDateMetric
        | ProcessMiningFollowerOccurrenceMetric
        | ProcessMiningFrequencyMetric
        | ProcessMiningStartDateMetric
    ]
    grouping: (
        ProcessMiningAttributeBinning
        | ProcessMiningByActivityBinning
        | ProcessMiningDateBinning
        | ProcessMiningSimpleBinning
        | Unset
    ) = UNSET
    secondary_grouping: (
        ProcessMiningAttributeBinning
        | ProcessMiningByActivityBinning
        | ProcessMiningDateBinning
        | ProcessMiningSimpleBinning
        | Unset
    ) = UNSET
    options: ProcessMiningAggregationOptions | Unset = UNSET
    filters: ProcessMiningFilterSet | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.process_mining_attribute_value_metric import ProcessMiningAttributeValueMetric  # noqa: PLC0415
        from ..models.process_mining_by_activity_binning import ProcessMiningByActivityBinning  # noqa: PLC0415
        from ..models.process_mining_date_binning import ProcessMiningDateBinning  # noqa: PLC0415
        from ..models.process_mining_duration_metric import ProcessMiningDurationMetric  # noqa: PLC0415
        from ..models.process_mining_follower_occurrence_metric import ProcessMiningFollowerOccurrenceMetric  # noqa: PLC0415
        from ..models.process_mining_frequency_metric import ProcessMiningFrequencyMetric  # noqa: PLC0415
        from ..models.process_mining_scope_activity import ProcessMiningScopeActivity  # noqa: PLC0415
        from ..models.process_mining_scope_sequence import ProcessMiningScopeSequence  # noqa: PLC0415
        from ..models.process_mining_scope_simple import ProcessMiningScopeSimple  # noqa: PLC0415
        from ..models.process_mining_simple_binning import ProcessMiningSimpleBinning  # noqa: PLC0415
        from ..models.process_mining_start_date_metric import ProcessMiningStartDateMetric  # noqa: PLC0415

        scope: dict[str, Any]
        if isinstance(self.scope, ProcessMiningScopeSimple):
            scope = self.scope.to_dict()
        elif isinstance(self.scope, ProcessMiningScopeActivity):
            scope = self.scope.to_dict()
        elif isinstance(self.scope, ProcessMiningScopeSequence):
            scope = self.scope.to_dict()
        else:
            scope = self.scope.to_dict()

        metrics = []
        for metrics_item_data in self.metrics:
            metrics_item: dict[str, Any]
            if isinstance(metrics_item_data, ProcessMiningFrequencyMetric):
                metrics_item = metrics_item_data.to_dict()
            elif isinstance(metrics_item_data, ProcessMiningDurationMetric):
                metrics_item = metrics_item_data.to_dict()
            elif isinstance(metrics_item_data, ProcessMiningAttributeValueMetric):
                metrics_item = metrics_item_data.to_dict()
            elif isinstance(metrics_item_data, ProcessMiningFollowerOccurrenceMetric):
                metrics_item = metrics_item_data.to_dict()
            elif isinstance(metrics_item_data, ProcessMiningStartDateMetric):
                metrics_item = metrics_item_data.to_dict()
            else:
                metrics_item = metrics_item_data.to_dict()

            metrics.append(metrics_item)

        grouping: dict[str, Any] | Unset
        if isinstance(self.grouping, Unset):
            grouping = UNSET
        elif isinstance(self.grouping, ProcessMiningSimpleBinning):
            grouping = self.grouping.to_dict()
        elif isinstance(self.grouping, ProcessMiningDateBinning):
            grouping = self.grouping.to_dict()
        elif isinstance(self.grouping, ProcessMiningByActivityBinning):
            grouping = self.grouping.to_dict()
        else:
            grouping = self.grouping.to_dict()

        secondary_grouping: dict[str, Any] | Unset
        if isinstance(self.secondary_grouping, Unset):
            secondary_grouping = UNSET
        elif isinstance(self.secondary_grouping, ProcessMiningSimpleBinning):
            secondary_grouping = self.secondary_grouping.to_dict()
        elif isinstance(self.secondary_grouping, ProcessMiningDateBinning):
            secondary_grouping = self.secondary_grouping.to_dict()
        elif isinstance(self.secondary_grouping, ProcessMiningByActivityBinning):
            secondary_grouping = self.secondary_grouping.to_dict()
        else:
            secondary_grouping = self.secondary_grouping.to_dict()

        options: dict[str, Any] | Unset = UNSET
        if not isinstance(self.options, Unset):
            options = self.options.to_dict()

        filters: dict[str, Any] | Unset = UNSET
        if not isinstance(self.filters, Unset):
            filters = self.filters.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "scope": scope,
                "metrics": metrics,
            }
        )
        if grouping is not UNSET:
            field_dict["grouping"] = grouping
        if secondary_grouping is not UNSET:
            field_dict["secondaryGrouping"] = secondary_grouping
        if options is not UNSET:
            field_dict["options"] = options
        if filters is not UNSET:
            field_dict["filters"] = filters

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.process_mining_aggregation_options import ProcessMiningAggregationOptions  # noqa: PLC0415
        from ..models.process_mining_attribute_binning import ProcessMiningAttributeBinning  # noqa: PLC0415
        from ..models.process_mining_attribute_value_metric import ProcessMiningAttributeValueMetric  # noqa: PLC0415
        from ..models.process_mining_by_activity_binning import ProcessMiningByActivityBinning  # noqa: PLC0415
        from ..models.process_mining_date_binning import ProcessMiningDateBinning  # noqa: PLC0415
        from ..models.process_mining_duration_metric import ProcessMiningDurationMetric  # noqa: PLC0415
        from ..models.process_mining_end_date_metric import ProcessMiningEndDateMetric  # noqa: PLC0415
        from ..models.process_mining_filter_set import ProcessMiningFilterSet  # noqa: PLC0415
        from ..models.process_mining_follower_occurrence_metric import ProcessMiningFollowerOccurrenceMetric  # noqa: PLC0415
        from ..models.process_mining_frequency_metric import ProcessMiningFrequencyMetric  # noqa: PLC0415
        from ..models.process_mining_scope_activity import ProcessMiningScopeActivity  # noqa: PLC0415
        from ..models.process_mining_scope_all_sequences import ProcessMiningScopeAllSequences  # noqa: PLC0415
        from ..models.process_mining_scope_sequence import ProcessMiningScopeSequence  # noqa: PLC0415
        from ..models.process_mining_scope_simple import ProcessMiningScopeSimple  # noqa: PLC0415
        from ..models.process_mining_simple_binning import ProcessMiningSimpleBinning  # noqa: PLC0415
        from ..models.process_mining_start_date_metric import ProcessMiningStartDateMetric  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_scope(
            data: object,
        ) -> (
            ProcessMiningScopeActivity
            | ProcessMiningScopeAllSequences
            | ProcessMiningScopeSequence
            | ProcessMiningScopeSimple
        ):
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
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                scope_type_2 = ProcessMiningScopeSequence.from_dict(data)

                return scope_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            scope_type_3 = ProcessMiningScopeAllSequences.from_dict(data)

            return scope_type_3

        scope = _parse_scope(d.pop("scope"))

        metrics = []
        _metrics = d.pop("metrics")
        for metrics_item_data in _metrics:

            def _parse_metrics_item(
                data: object,
            ) -> (
                ProcessMiningAttributeValueMetric
                | ProcessMiningDurationMetric
                | ProcessMiningEndDateMetric
                | ProcessMiningFollowerOccurrenceMetric
                | ProcessMiningFrequencyMetric
                | ProcessMiningStartDateMetric
            ):
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    metrics_item_type_0 = ProcessMiningFrequencyMetric.from_dict(data)

                    return metrics_item_type_0
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    metrics_item_type_1 = ProcessMiningDurationMetric.from_dict(data)

                    return metrics_item_type_1
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    metrics_item_type_2 = ProcessMiningAttributeValueMetric.from_dict(data)

                    return metrics_item_type_2
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    metrics_item_type_3 = ProcessMiningFollowerOccurrenceMetric.from_dict(data)

                    return metrics_item_type_3
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    metrics_item_type_4 = ProcessMiningStartDateMetric.from_dict(data)

                    return metrics_item_type_4
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                if not isinstance(data, dict):
                    raise TypeError()
                metrics_item_type_5 = ProcessMiningEndDateMetric.from_dict(data)

                return metrics_item_type_5

            metrics_item = _parse_metrics_item(metrics_item_data)

            metrics.append(metrics_item)

        def _parse_grouping(
            data: object,
        ) -> (
            ProcessMiningAttributeBinning
            | ProcessMiningByActivityBinning
            | ProcessMiningDateBinning
            | ProcessMiningSimpleBinning
            | Unset
        ):
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                grouping_type_0 = ProcessMiningSimpleBinning.from_dict(data)

                return grouping_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                grouping_type_1 = ProcessMiningDateBinning.from_dict(data)

                return grouping_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                grouping_type_2 = ProcessMiningByActivityBinning.from_dict(data)

                return grouping_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            grouping_type_3 = ProcessMiningAttributeBinning.from_dict(data)

            return grouping_type_3

        grouping = _parse_grouping(d.pop("grouping", UNSET))

        def _parse_secondary_grouping(
            data: object,
        ) -> (
            ProcessMiningAttributeBinning
            | ProcessMiningByActivityBinning
            | ProcessMiningDateBinning
            | ProcessMiningSimpleBinning
            | Unset
        ):
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                secondary_grouping_type_0 = ProcessMiningSimpleBinning.from_dict(data)

                return secondary_grouping_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                secondary_grouping_type_1 = ProcessMiningDateBinning.from_dict(data)

                return secondary_grouping_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                secondary_grouping_type_2 = ProcessMiningByActivityBinning.from_dict(data)

                return secondary_grouping_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            secondary_grouping_type_3 = ProcessMiningAttributeBinning.from_dict(data)

            return secondary_grouping_type_3

        secondary_grouping = _parse_secondary_grouping(d.pop("secondaryGrouping", UNSET))

        _options = d.pop("options", UNSET)
        options: ProcessMiningAggregationOptions | Unset
        if isinstance(_options, Unset):
            options = UNSET
        else:
            options = ProcessMiningAggregationOptions.from_dict(_options)

        _filters = d.pop("filters", UNSET)
        filters: ProcessMiningFilterSet | Unset
        if isinstance(_filters, Unset):
            filters = UNSET
        else:
            filters = ProcessMiningFilterSet.from_dict(_filters)

        process_mining_aggregation_query = cls(
            scope=scope,
            metrics=metrics,
            grouping=grouping,
            secondary_grouping=secondary_grouping,
            options=options,
            filters=filters,
        )

        process_mining_aggregation_query.additional_properties = d
        return process_mining_aggregation_query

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
