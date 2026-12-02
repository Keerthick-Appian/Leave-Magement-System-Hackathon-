from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.process_mining_duration_metric import ProcessMiningDurationMetric
    from ..models.process_mining_filter_set import ProcessMiningFilterSet
    from ..models.process_mining_follower_occurrence_metric import ProcessMiningFollowerOccurrenceMetric
    from ..models.process_mining_frequency_metric import ProcessMiningFrequencyMetric


T = TypeVar("T", bound="ProcessMiningAttributesRequest")


@_attrs_define
class ProcessMiningAttributesRequest:
    """
    Attributes:
        metric (ProcessMiningDurationMetric | ProcessMiningFollowerOccurrenceMetric | ProcessMiningFrequencyMetric):
            Aggregation metric to compute per attribute value
        attributes (list[str] | Unset): Categorical attribute names to explore. If omitted, all are returned.
        filters (ProcessMiningFilterSet | Unset): Set of filters for Cases, Events, and Followers
        value_filter (str | Unset): Only return values matching this text
        query_value_counts (bool | Unset):  Default: False.
    """

    metric: ProcessMiningDurationMetric | ProcessMiningFollowerOccurrenceMetric | ProcessMiningFrequencyMetric
    attributes: list[str] | Unset = UNSET
    filters: ProcessMiningFilterSet | Unset = UNSET
    value_filter: str | Unset = UNSET
    query_value_counts: bool | Unset = False
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.process_mining_duration_metric import ProcessMiningDurationMetric  # noqa: PLC0415
        from ..models.process_mining_frequency_metric import ProcessMiningFrequencyMetric  # noqa: PLC0415

        metric: dict[str, Any]
        if isinstance(self.metric, ProcessMiningFrequencyMetric):
            metric = self.metric.to_dict()
        elif isinstance(self.metric, ProcessMiningDurationMetric):
            metric = self.metric.to_dict()
        else:
            metric = self.metric.to_dict()

        attributes: list[str] | Unset = UNSET
        if not isinstance(self.attributes, Unset):
            attributes = self.attributes

        filters: dict[str, Any] | Unset = UNSET
        if not isinstance(self.filters, Unset):
            filters = self.filters.to_dict()

        value_filter = self.value_filter

        query_value_counts = self.query_value_counts

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "metric": metric,
            }
        )
        if attributes is not UNSET:
            field_dict["attributes"] = attributes
        if filters is not UNSET:
            field_dict["filters"] = filters
        if value_filter is not UNSET:
            field_dict["valueFilter"] = value_filter
        if query_value_counts is not UNSET:
            field_dict["queryValueCounts"] = query_value_counts

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.process_mining_duration_metric import ProcessMiningDurationMetric  # noqa: PLC0415
        from ..models.process_mining_filter_set import ProcessMiningFilterSet  # noqa: PLC0415
        from ..models.process_mining_follower_occurrence_metric import ProcessMiningFollowerOccurrenceMetric  # noqa: PLC0415
        from ..models.process_mining_frequency_metric import ProcessMiningFrequencyMetric  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_metric(
            data: object,
        ) -> ProcessMiningDurationMetric | ProcessMiningFollowerOccurrenceMetric | ProcessMiningFrequencyMetric:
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
            if not isinstance(data, dict):
                raise TypeError()
            metric_type_2 = ProcessMiningFollowerOccurrenceMetric.from_dict(data)

            return metric_type_2

        metric = _parse_metric(d.pop("metric"))

        attributes = cast(list[str], d.pop("attributes", UNSET))

        _filters = d.pop("filters", UNSET)
        filters: ProcessMiningFilterSet | Unset
        if isinstance(_filters, Unset):
            filters = UNSET
        else:
            filters = ProcessMiningFilterSet.from_dict(_filters)

        value_filter = d.pop("valueFilter", UNSET)

        query_value_counts = d.pop("queryValueCounts", UNSET)

        process_mining_attributes_request = cls(
            metric=metric,
            attributes=attributes,
            filters=filters,
            value_filter=value_filter,
            query_value_counts=query_value_counts,
        )

        process_mining_attributes_request.additional_properties = d
        return process_mining_attributes_request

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
