from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.report_process_data_config_query_type import ReportProcessDataConfigQueryType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.report_sort import ReportSort
    from ..models.report_time_filter_config import ReportTimeFilterConfig


T = TypeVar("T", bound="ReportProcessDataConfig")


@_attrs_define
class ReportProcessDataConfig:
    """Data configuration for a PROCESS report. Controls process-specific query perspective, time filter, and sort order.

    Attributes:
        query_type (ReportProcessDataConfigQueryType | Unset): The query perspective for this report. CASE: one row per
            case. ACTIVITY: one row per event.
             Default: ReportProcessDataConfigQueryType.CASEQUERY.
        time_filter_config (ReportTimeFilterConfig | Unset): Configuration for the time range filter displayed above the
            report.
        sorts (list[ReportSort] | Unset): Sort order for the report data. Limited to 50 (one per column maximum).
    """

    query_type: ReportProcessDataConfigQueryType | Unset = ReportProcessDataConfigQueryType.CASEQUERY
    time_filter_config: ReportTimeFilterConfig | Unset = UNSET
    sorts: list[ReportSort] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        query_type: str | Unset = UNSET
        if not isinstance(self.query_type, Unset):
            query_type = self.query_type.value

        time_filter_config: dict[str, Any] | Unset = UNSET
        if not isinstance(self.time_filter_config, Unset):
            time_filter_config = self.time_filter_config.to_dict()

        sorts: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.sorts, Unset):
            sorts = []
            for sorts_item_data in self.sorts:
                sorts_item = sorts_item_data.to_dict()
                sorts.append(sorts_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if query_type is not UNSET:
            field_dict["queryType"] = query_type
        if time_filter_config is not UNSET:
            field_dict["timeFilterConfig"] = time_filter_config
        if sorts is not UNSET:
            field_dict["sorts"] = sorts

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.report_sort import ReportSort  # noqa: PLC0415
        from ..models.report_time_filter_config import ReportTimeFilterConfig  # noqa: PLC0415

        d = dict(src_dict)
        _query_type = d.pop("queryType", UNSET)
        query_type: ReportProcessDataConfigQueryType | Unset
        if isinstance(_query_type, Unset):
            query_type = UNSET
        else:
            query_type = ReportProcessDataConfigQueryType(_query_type)

        _time_filter_config = d.pop("timeFilterConfig", UNSET)
        time_filter_config: ReportTimeFilterConfig | Unset
        if isinstance(_time_filter_config, Unset):
            time_filter_config = UNSET
        else:
            time_filter_config = ReportTimeFilterConfig.from_dict(_time_filter_config)

        _sorts = d.pop("sorts", UNSET)
        sorts: list[ReportSort] | Unset = UNSET
        if _sorts is not UNSET:
            sorts = []
            for sorts_item_data in _sorts:
                sorts_item = ReportSort.from_dict(sorts_item_data)

                sorts.append(sorts_item)

        report_process_data_config = cls(
            query_type=query_type,
            time_filter_config=time_filter_config,
            sorts=sorts,
        )

        report_process_data_config.additional_properties = d
        return report_process_data_config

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
