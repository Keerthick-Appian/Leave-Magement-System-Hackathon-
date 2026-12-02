from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.report_dataset_data_config_filter_mode import ReportDatasetDataConfigFilterMode
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.report_actions_config import ReportActionsConfig
    from ..models.report_data_filter import ReportDataFilter
    from ..models.report_field_rename import ReportFieldRename
    from ..models.report_link_config import ReportLinkConfig
    from ..models.report_sort import ReportSort
    from ..models.report_user_filter_config import ReportUserFilterConfig


T = TypeVar("T", bound="ReportDatasetDataConfig")


@_attrs_define
class ReportDatasetDataConfig:
    """
    Attributes:
        data_filters (list[ReportDataFilter] | Unset): Server-side data filters applied before rendering. Limited to 10
            to match the maximum enforced by the Reports UI.
        filter_mode (ReportDatasetDataConfigFilterMode | Unset): Logical operator combining multiple data filters.
        sorts (list[ReportSort] | Unset): Sort order for the report data. Limited to 50 (one per column maximum).
        links_config (list[ReportLinkConfig] | Unset): Fields rendered as clickable links in the grid. Limited to 50
            (one per column maximum).
        user_filters_config (list[ReportUserFilterConfig] | Unset): User-facing filter controls displayed above the
            report. Limited to 10 to match the maximum enforced by the Reports UI.
        actions_config (ReportActionsConfig | Unset):
        drilldown_report_uuid (str | Unset): Appian ID of another report used as the drilldown target.
        query_info_to_field_renames (list[ReportFieldRename] | Unset): Custom display name mappings for record fields.
            Limited to 50 (one per column maximum).
    """

    data_filters: list[ReportDataFilter] | Unset = UNSET
    filter_mode: ReportDatasetDataConfigFilterMode | Unset = UNSET
    sorts: list[ReportSort] | Unset = UNSET
    links_config: list[ReportLinkConfig] | Unset = UNSET
    user_filters_config: list[ReportUserFilterConfig] | Unset = UNSET
    actions_config: ReportActionsConfig | Unset = UNSET
    drilldown_report_uuid: str | Unset = UNSET
    query_info_to_field_renames: list[ReportFieldRename] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        data_filters: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.data_filters, Unset):
            data_filters = []
            for data_filters_item_data in self.data_filters:
                data_filters_item = data_filters_item_data.to_dict()
                data_filters.append(data_filters_item)

        filter_mode: str | Unset = UNSET
        if not isinstance(self.filter_mode, Unset):
            filter_mode = self.filter_mode.value

        sorts: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.sorts, Unset):
            sorts = []
            for sorts_item_data in self.sorts:
                sorts_item = sorts_item_data.to_dict()
                sorts.append(sorts_item)

        links_config: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.links_config, Unset):
            links_config = []
            for links_config_item_data in self.links_config:
                links_config_item = links_config_item_data.to_dict()
                links_config.append(links_config_item)

        user_filters_config: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.user_filters_config, Unset):
            user_filters_config = []
            for user_filters_config_item_data in self.user_filters_config:
                user_filters_config_item = user_filters_config_item_data.to_dict()
                user_filters_config.append(user_filters_config_item)

        actions_config: dict[str, Any] | Unset = UNSET
        if not isinstance(self.actions_config, Unset):
            actions_config = self.actions_config.to_dict()

        drilldown_report_uuid = self.drilldown_report_uuid

        query_info_to_field_renames: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.query_info_to_field_renames, Unset):
            query_info_to_field_renames = []
            for query_info_to_field_renames_item_data in self.query_info_to_field_renames:
                query_info_to_field_renames_item = query_info_to_field_renames_item_data.to_dict()
                query_info_to_field_renames.append(query_info_to_field_renames_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if data_filters is not UNSET:
            field_dict["dataFilters"] = data_filters
        if filter_mode is not UNSET:
            field_dict["filterMode"] = filter_mode
        if sorts is not UNSET:
            field_dict["sorts"] = sorts
        if links_config is not UNSET:
            field_dict["linksConfig"] = links_config
        if user_filters_config is not UNSET:
            field_dict["userFiltersConfig"] = user_filters_config
        if actions_config is not UNSET:
            field_dict["actionsConfig"] = actions_config
        if drilldown_report_uuid is not UNSET:
            field_dict["drilldownReportUuid"] = drilldown_report_uuid
        if query_info_to_field_renames is not UNSET:
            field_dict["queryInfoToFieldRenames"] = query_info_to_field_renames

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.report_actions_config import ReportActionsConfig  # noqa: PLC0415
        from ..models.report_data_filter import ReportDataFilter  # noqa: PLC0415
        from ..models.report_field_rename import ReportFieldRename  # noqa: PLC0415
        from ..models.report_link_config import ReportLinkConfig  # noqa: PLC0415
        from ..models.report_sort import ReportSort  # noqa: PLC0415
        from ..models.report_user_filter_config import ReportUserFilterConfig  # noqa: PLC0415

        d = dict(src_dict)
        _data_filters = d.pop("dataFilters", UNSET)
        data_filters: list[ReportDataFilter] | Unset = UNSET
        if _data_filters is not UNSET:
            data_filters = []
            for data_filters_item_data in _data_filters:
                data_filters_item = ReportDataFilter.from_dict(data_filters_item_data)

                data_filters.append(data_filters_item)

        _filter_mode = d.pop("filterMode", UNSET)
        filter_mode: ReportDatasetDataConfigFilterMode | Unset
        if isinstance(_filter_mode, Unset):
            filter_mode = UNSET
        else:
            filter_mode = ReportDatasetDataConfigFilterMode(_filter_mode)

        _sorts = d.pop("sorts", UNSET)
        sorts: list[ReportSort] | Unset = UNSET
        if _sorts is not UNSET:
            sorts = []
            for sorts_item_data in _sorts:
                sorts_item = ReportSort.from_dict(sorts_item_data)

                sorts.append(sorts_item)

        _links_config = d.pop("linksConfig", UNSET)
        links_config: list[ReportLinkConfig] | Unset = UNSET
        if _links_config is not UNSET:
            links_config = []
            for links_config_item_data in _links_config:
                links_config_item = ReportLinkConfig.from_dict(links_config_item_data)

                links_config.append(links_config_item)

        _user_filters_config = d.pop("userFiltersConfig", UNSET)
        user_filters_config: list[ReportUserFilterConfig] | Unset = UNSET
        if _user_filters_config is not UNSET:
            user_filters_config = []
            for user_filters_config_item_data in _user_filters_config:
                user_filters_config_item = ReportUserFilterConfig.from_dict(user_filters_config_item_data)

                user_filters_config.append(user_filters_config_item)

        _actions_config = d.pop("actionsConfig", UNSET)
        actions_config: ReportActionsConfig | Unset
        if isinstance(_actions_config, Unset):
            actions_config = UNSET
        else:
            actions_config = ReportActionsConfig.from_dict(_actions_config)

        drilldown_report_uuid = d.pop("drilldownReportUuid", UNSET)

        _query_info_to_field_renames = d.pop("queryInfoToFieldRenames", UNSET)
        query_info_to_field_renames: list[ReportFieldRename] | Unset = UNSET
        if _query_info_to_field_renames is not UNSET:
            query_info_to_field_renames = []
            for query_info_to_field_renames_item_data in _query_info_to_field_renames:
                query_info_to_field_renames_item = ReportFieldRename.from_dict(query_info_to_field_renames_item_data)

                query_info_to_field_renames.append(query_info_to_field_renames_item)

        report_dataset_data_config = cls(
            data_filters=data_filters,
            filter_mode=filter_mode,
            sorts=sorts,
            links_config=links_config,
            user_filters_config=user_filters_config,
            actions_config=actions_config,
            drilldown_report_uuid=drilldown_report_uuid,
            query_info_to_field_renames=query_info_to_field_renames,
        )

        report_dataset_data_config.additional_properties = d
        return report_dataset_data_config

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
