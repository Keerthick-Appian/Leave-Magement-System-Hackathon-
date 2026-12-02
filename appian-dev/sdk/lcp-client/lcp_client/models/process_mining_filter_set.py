from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.process_mining_activity_duration_filter import ProcessMiningActivityDurationFilter
    from ..models.process_mining_activity_filter import ProcessMiningActivityFilter
    from ..models.process_mining_case_name_filter import ProcessMiningCaseNameFilter
    from ..models.process_mining_categorical_attribute_filter import ProcessMiningCategoricalAttributeFilter
    from ..models.process_mining_endpoint_filter import ProcessMiningEndpointFilter
    from ..models.process_mining_event_duration_filter import ProcessMiningEventDurationFilter
    from ..models.process_mining_event_timespan_filter import ProcessMiningEventTimespanFilter
    from ..models.process_mining_follower_duration_filter import ProcessMiningFollowerDurationFilter
    from ..models.process_mining_follower_filter import ProcessMiningFollowerFilter
    from ..models.process_mining_hide_activity_filter import ProcessMiningHideActivityFilter
    from ..models.process_mining_start_filter import ProcessMiningStartFilter
    from ..models.process_mining_time_range_filter import ProcessMiningTimeRangeFilter
    from ..models.process_mining_trace_duration_filter import ProcessMiningTraceDurationFilter


T = TypeVar("T", bound="ProcessMiningFilterSet")


@_attrs_define
class ProcessMiningFilterSet:
    """Set of filters for Cases, Events, and Followers

    Attributes:
        case_filters (list[ProcessMiningActivityDurationFilter | ProcessMiningActivityFilter |
            ProcessMiningCaseNameFilter | ProcessMiningCategoricalAttributeFilter | ProcessMiningEndpointFilter |
            ProcessMiningFollowerDurationFilter | ProcessMiningStartFilter | ProcessMiningTimeRangeFilter |
            ProcessMiningTraceDurationFilter] | Unset):
        event_filters (list[ProcessMiningEventDurationFilter | ProcessMiningEventTimespanFilter |
            ProcessMiningHideActivityFilter] | Unset):
        follower_filters (list[ProcessMiningFollowerFilter] | Unset):
    """

    case_filters: (
        list[
            ProcessMiningActivityDurationFilter
            | ProcessMiningActivityFilter
            | ProcessMiningCaseNameFilter
            | ProcessMiningCategoricalAttributeFilter
            | ProcessMiningEndpointFilter
            | ProcessMiningFollowerDurationFilter
            | ProcessMiningStartFilter
            | ProcessMiningTimeRangeFilter
            | ProcessMiningTraceDurationFilter
        ]
        | Unset
    ) = UNSET
    event_filters: (
        list[ProcessMiningEventDurationFilter | ProcessMiningEventTimespanFilter | ProcessMiningHideActivityFilter]
        | Unset
    ) = UNSET
    follower_filters: list[ProcessMiningFollowerFilter] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.process_mining_activity_duration_filter import ProcessMiningActivityDurationFilter  # noqa: PLC0415
        from ..models.process_mining_activity_filter import ProcessMiningActivityFilter  # noqa: PLC0415
        from ..models.process_mining_case_name_filter import ProcessMiningCaseNameFilter  # noqa: PLC0415
        from ..models.process_mining_categorical_attribute_filter import ProcessMiningCategoricalAttributeFilter  # noqa: PLC0415
        from ..models.process_mining_endpoint_filter import ProcessMiningEndpointFilter  # noqa: PLC0415
        from ..models.process_mining_event_timespan_filter import ProcessMiningEventTimespanFilter  # noqa: PLC0415
        from ..models.process_mining_hide_activity_filter import ProcessMiningHideActivityFilter  # noqa: PLC0415
        from ..models.process_mining_start_filter import ProcessMiningStartFilter  # noqa: PLC0415
        from ..models.process_mining_time_range_filter import ProcessMiningTimeRangeFilter  # noqa: PLC0415
        from ..models.process_mining_trace_duration_filter import ProcessMiningTraceDurationFilter  # noqa: PLC0415

        case_filters: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.case_filters, Unset):
            case_filters = []
            for case_filters_item_data in self.case_filters:
                case_filters_item: dict[str, Any]
                if isinstance(case_filters_item_data, ProcessMiningActivityFilter):
                    case_filters_item = case_filters_item_data.to_dict()
                elif isinstance(case_filters_item_data, ProcessMiningCategoricalAttributeFilter):
                    case_filters_item = case_filters_item_data.to_dict()
                elif isinstance(case_filters_item_data, ProcessMiningActivityDurationFilter):
                    case_filters_item = case_filters_item_data.to_dict()
                elif isinstance(case_filters_item_data, ProcessMiningTimeRangeFilter):
                    case_filters_item = case_filters_item_data.to_dict()
                elif isinstance(case_filters_item_data, ProcessMiningStartFilter):
                    case_filters_item = case_filters_item_data.to_dict()
                elif isinstance(case_filters_item_data, ProcessMiningEndpointFilter):
                    case_filters_item = case_filters_item_data.to_dict()
                elif isinstance(case_filters_item_data, ProcessMiningTraceDurationFilter):
                    case_filters_item = case_filters_item_data.to_dict()
                elif isinstance(case_filters_item_data, ProcessMiningCaseNameFilter):
                    case_filters_item = case_filters_item_data.to_dict()
                else:
                    case_filters_item = case_filters_item_data.to_dict()

                case_filters.append(case_filters_item)

        event_filters: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.event_filters, Unset):
            event_filters = []
            for event_filters_item_data in self.event_filters:
                event_filters_item: dict[str, Any]
                if isinstance(event_filters_item_data, ProcessMiningHideActivityFilter):
                    event_filters_item = event_filters_item_data.to_dict()
                elif isinstance(event_filters_item_data, ProcessMiningEventTimespanFilter):
                    event_filters_item = event_filters_item_data.to_dict()
                else:
                    event_filters_item = event_filters_item_data.to_dict()

                event_filters.append(event_filters_item)

        follower_filters: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.follower_filters, Unset):
            follower_filters = []
            for follower_filters_item_data in self.follower_filters:
                follower_filters_item = follower_filters_item_data.to_dict()
                follower_filters.append(follower_filters_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if case_filters is not UNSET:
            field_dict["caseFilters"] = case_filters
        if event_filters is not UNSET:
            field_dict["eventFilters"] = event_filters
        if follower_filters is not UNSET:
            field_dict["followerFilters"] = follower_filters

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.process_mining_activity_duration_filter import ProcessMiningActivityDurationFilter  # noqa: PLC0415
        from ..models.process_mining_activity_filter import ProcessMiningActivityFilter  # noqa: PLC0415
        from ..models.process_mining_case_name_filter import ProcessMiningCaseNameFilter  # noqa: PLC0415
        from ..models.process_mining_categorical_attribute_filter import ProcessMiningCategoricalAttributeFilter  # noqa: PLC0415
        from ..models.process_mining_endpoint_filter import ProcessMiningEndpointFilter  # noqa: PLC0415
        from ..models.process_mining_event_duration_filter import ProcessMiningEventDurationFilter  # noqa: PLC0415
        from ..models.process_mining_event_timespan_filter import ProcessMiningEventTimespanFilter  # noqa: PLC0415
        from ..models.process_mining_follower_duration_filter import ProcessMiningFollowerDurationFilter  # noqa: PLC0415
        from ..models.process_mining_follower_filter import ProcessMiningFollowerFilter  # noqa: PLC0415
        from ..models.process_mining_hide_activity_filter import ProcessMiningHideActivityFilter  # noqa: PLC0415
        from ..models.process_mining_start_filter import ProcessMiningStartFilter  # noqa: PLC0415
        from ..models.process_mining_time_range_filter import ProcessMiningTimeRangeFilter  # noqa: PLC0415
        from ..models.process_mining_trace_duration_filter import ProcessMiningTraceDurationFilter  # noqa: PLC0415

        d = dict(src_dict)
        _case_filters = d.pop("caseFilters", UNSET)
        case_filters: (
            list[
                ProcessMiningActivityDurationFilter
                | ProcessMiningActivityFilter
                | ProcessMiningCaseNameFilter
                | ProcessMiningCategoricalAttributeFilter
                | ProcessMiningEndpointFilter
                | ProcessMiningFollowerDurationFilter
                | ProcessMiningStartFilter
                | ProcessMiningTimeRangeFilter
                | ProcessMiningTraceDurationFilter
            ]
            | Unset
        ) = UNSET
        if _case_filters is not UNSET:
            case_filters = []
            for case_filters_item_data in _case_filters:

                def _parse_case_filters_item(
                    data: object,
                ) -> (
                    ProcessMiningActivityDurationFilter
                    | ProcessMiningActivityFilter
                    | ProcessMiningCaseNameFilter
                    | ProcessMiningCategoricalAttributeFilter
                    | ProcessMiningEndpointFilter
                    | ProcessMiningFollowerDurationFilter
                    | ProcessMiningStartFilter
                    | ProcessMiningTimeRangeFilter
                    | ProcessMiningTraceDurationFilter
                ):
                    try:
                        if not isinstance(data, dict):
                            raise TypeError()
                        case_filters_item_type_0 = ProcessMiningActivityFilter.from_dict(data)

                        return case_filters_item_type_0
                    except (TypeError, ValueError, AttributeError, KeyError):
                        pass
                    try:
                        if not isinstance(data, dict):
                            raise TypeError()
                        case_filters_item_type_1 = ProcessMiningCategoricalAttributeFilter.from_dict(data)

                        return case_filters_item_type_1
                    except (TypeError, ValueError, AttributeError, KeyError):
                        pass
                    try:
                        if not isinstance(data, dict):
                            raise TypeError()
                        case_filters_item_type_2 = ProcessMiningActivityDurationFilter.from_dict(data)

                        return case_filters_item_type_2
                    except (TypeError, ValueError, AttributeError, KeyError):
                        pass
                    try:
                        if not isinstance(data, dict):
                            raise TypeError()
                        case_filters_item_type_3 = ProcessMiningTimeRangeFilter.from_dict(data)

                        return case_filters_item_type_3
                    except (TypeError, ValueError, AttributeError, KeyError):
                        pass
                    try:
                        if not isinstance(data, dict):
                            raise TypeError()
                        case_filters_item_type_4 = ProcessMiningStartFilter.from_dict(data)

                        return case_filters_item_type_4
                    except (TypeError, ValueError, AttributeError, KeyError):
                        pass
                    try:
                        if not isinstance(data, dict):
                            raise TypeError()
                        case_filters_item_type_5 = ProcessMiningEndpointFilter.from_dict(data)

                        return case_filters_item_type_5
                    except (TypeError, ValueError, AttributeError, KeyError):
                        pass
                    try:
                        if not isinstance(data, dict):
                            raise TypeError()
                        case_filters_item_type_6 = ProcessMiningTraceDurationFilter.from_dict(data)

                        return case_filters_item_type_6
                    except (TypeError, ValueError, AttributeError, KeyError):
                        pass
                    try:
                        if not isinstance(data, dict):
                            raise TypeError()
                        case_filters_item_type_7 = ProcessMiningCaseNameFilter.from_dict(data)

                        return case_filters_item_type_7
                    except (TypeError, ValueError, AttributeError, KeyError):
                        pass
                    if not isinstance(data, dict):
                        raise TypeError()
                    case_filters_item_type_8 = ProcessMiningFollowerDurationFilter.from_dict(data)

                    return case_filters_item_type_8

                case_filters_item = _parse_case_filters_item(case_filters_item_data)

                case_filters.append(case_filters_item)

        _event_filters = d.pop("eventFilters", UNSET)
        event_filters: (
            list[ProcessMiningEventDurationFilter | ProcessMiningEventTimespanFilter | ProcessMiningHideActivityFilter]
            | Unset
        ) = UNSET
        if _event_filters is not UNSET:
            event_filters = []
            for event_filters_item_data in _event_filters:

                def _parse_event_filters_item(
                    data: object,
                ) -> (
                    ProcessMiningEventDurationFilter
                    | ProcessMiningEventTimespanFilter
                    | ProcessMiningHideActivityFilter
                ):
                    try:
                        if not isinstance(data, dict):
                            raise TypeError()
                        event_filters_item_type_0 = ProcessMiningHideActivityFilter.from_dict(data)

                        return event_filters_item_type_0
                    except (TypeError, ValueError, AttributeError, KeyError):
                        pass
                    try:
                        if not isinstance(data, dict):
                            raise TypeError()
                        event_filters_item_type_1 = ProcessMiningEventTimespanFilter.from_dict(data)

                        return event_filters_item_type_1
                    except (TypeError, ValueError, AttributeError, KeyError):
                        pass
                    if not isinstance(data, dict):
                        raise TypeError()
                    event_filters_item_type_2 = ProcessMiningEventDurationFilter.from_dict(data)

                    return event_filters_item_type_2

                event_filters_item = _parse_event_filters_item(event_filters_item_data)

                event_filters.append(event_filters_item)

        _follower_filters = d.pop("followerFilters", UNSET)
        follower_filters: list[ProcessMiningFollowerFilter] | Unset = UNSET
        if _follower_filters is not UNSET:
            follower_filters = []
            for follower_filters_item_data in _follower_filters:
                follower_filters_item = ProcessMiningFollowerFilter.from_dict(follower_filters_item_data)

                follower_filters.append(follower_filters_item)

        process_mining_filter_set = cls(
            case_filters=case_filters,
            event_filters=event_filters,
            follower_filters=follower_filters,
        )

        process_mining_filter_set.additional_properties = d
        return process_mining_filter_set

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
