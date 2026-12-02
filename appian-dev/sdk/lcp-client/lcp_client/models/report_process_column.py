from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.report_process_column_duration_format_selection import ReportProcessColumnDurationFormatSelection
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.report_grouping_column_config import ReportGroupingColumnConfig
    from ..models.report_measure_column_config import ReportMeasureColumnConfig
    from ..models.report_number_format import ReportNumberFormat
    from ..models.report_selection_column_config import ReportSelectionColumnConfig


T = TypeVar("T", bound="ReportProcessColumn")


@_attrs_define
class ReportProcessColumn:
    """A column in a PROCESS report. The fieldQueryInfo contains either a Business Process field UUID (for case attributes)
    or a static field reference from GET /design-objects/reports/process/built-in-fields.

        Attributes:
            field_query_info (str): A Business Process field UUID or a built-in field reference (e.g., from GET /design-
                objects/reports/process/built-in-fields).
            column_config (ReportGroupingColumnConfig | ReportMeasureColumnConfig | ReportSelectionColumnConfig): Column
                type configuration — see ADR-APAPI-0002 (Option 5). This is a thin oneOf parent with only the discriminator
                property.
            date_format_selection (str | Unset): Display format for date values (e.g., MM/DD/YYYY).
            number_format_selection (ReportNumberFormat | Unset): Number formatting configuration for a report column.
            duration_format_selection (ReportProcessColumnDurationFormatSelection | Unset): Display format for duration
                values.
    """

    field_query_info: str
    column_config: ReportGroupingColumnConfig | ReportMeasureColumnConfig | ReportSelectionColumnConfig
    date_format_selection: str | Unset = UNSET
    number_format_selection: ReportNumberFormat | Unset = UNSET
    duration_format_selection: ReportProcessColumnDurationFormatSelection | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.report_grouping_column_config import ReportGroupingColumnConfig  # noqa: PLC0415
        from ..models.report_selection_column_config import ReportSelectionColumnConfig  # noqa: PLC0415

        field_query_info = self.field_query_info

        column_config: dict[str, Any]
        if isinstance(self.column_config, ReportSelectionColumnConfig):
            column_config = self.column_config.to_dict()
        elif isinstance(self.column_config, ReportGroupingColumnConfig):
            column_config = self.column_config.to_dict()
        else:
            column_config = self.column_config.to_dict()

        date_format_selection = self.date_format_selection

        number_format_selection: dict[str, Any] | Unset = UNSET
        if not isinstance(self.number_format_selection, Unset):
            number_format_selection = self.number_format_selection.to_dict()

        duration_format_selection: str | Unset = UNSET
        if not isinstance(self.duration_format_selection, Unset):
            duration_format_selection = self.duration_format_selection.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "fieldQueryInfo": field_query_info,
                "columnConfig": column_config,
            }
        )
        if date_format_selection is not UNSET:
            field_dict["dateFormatSelection"] = date_format_selection
        if number_format_selection is not UNSET:
            field_dict["numberFormatSelection"] = number_format_selection
        if duration_format_selection is not UNSET:
            field_dict["durationFormatSelection"] = duration_format_selection

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.report_grouping_column_config import ReportGroupingColumnConfig  # noqa: PLC0415
        from ..models.report_measure_column_config import ReportMeasureColumnConfig  # noqa: PLC0415
        from ..models.report_number_format import ReportNumberFormat  # noqa: PLC0415
        from ..models.report_selection_column_config import ReportSelectionColumnConfig  # noqa: PLC0415

        d = dict(src_dict)
        field_query_info = d.pop("fieldQueryInfo")

        def _parse_column_config(
            data: object,
        ) -> ReportGroupingColumnConfig | ReportMeasureColumnConfig | ReportSelectionColumnConfig:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_report_column_config_type_0 = ReportSelectionColumnConfig.from_dict(data)

                return componentsschemas_report_column_config_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_report_column_config_type_1 = ReportGroupingColumnConfig.from_dict(data)

                return componentsschemas_report_column_config_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            componentsschemas_report_column_config_type_2 = ReportMeasureColumnConfig.from_dict(data)

            return componentsschemas_report_column_config_type_2

        column_config = _parse_column_config(d.pop("columnConfig"))

        date_format_selection = d.pop("dateFormatSelection", UNSET)

        _number_format_selection = d.pop("numberFormatSelection", UNSET)
        number_format_selection: ReportNumberFormat | Unset
        if isinstance(_number_format_selection, Unset):
            number_format_selection = UNSET
        else:
            number_format_selection = ReportNumberFormat.from_dict(_number_format_selection)

        _duration_format_selection = d.pop("durationFormatSelection", UNSET)
        duration_format_selection: ReportProcessColumnDurationFormatSelection | Unset
        if isinstance(_duration_format_selection, Unset):
            duration_format_selection = UNSET
        else:
            duration_format_selection = ReportProcessColumnDurationFormatSelection(_duration_format_selection)

        report_process_column = cls(
            field_query_info=field_query_info,
            column_config=column_config,
            date_format_selection=date_format_selection,
            number_format_selection=number_format_selection,
            duration_format_selection=duration_format_selection,
        )

        report_process_column.additional_properties = d
        return report_process_column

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
