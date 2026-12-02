from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.report_type import ReportType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.report_process_column import ReportProcessColumn


T = TypeVar("T", bound="CreateProcessReportRequest")


@_attrs_define
class CreateProcessReportRequest:
    """Create a freeform report backed by a Business Process. Uses the same column and visualization model as DATASET
    reports. Optionally include initial columns to pre-populate the column selection.

        Attributes:
            report_type (ReportType): Discriminator indicating the type of report.
            name (str): Display name of the report. Must be non-empty, non-blank, and at most 100 characters.
            business_process_appian_id (str): Appian ID of the Business Process that provides the data source.
            description (None | str | Unset): Optional description. Must be at most 250 characters.
            columns (list[ReportProcessColumn] | Unset): Optional initial column selection. If omitted, the report starts
                with no columns.
    """

    report_type: ReportType
    name: str
    business_process_appian_id: str
    description: None | str | Unset = UNSET
    columns: list[ReportProcessColumn] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        report_type = self.report_type.value

        name = self.name

        business_process_appian_id = self.business_process_appian_id

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        columns: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.columns, Unset):
            columns = []
            for columns_item_data in self.columns:
                columns_item = columns_item_data.to_dict()
                columns.append(columns_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "reportType": report_type,
                "name": name,
                "businessProcessAppianId": business_process_appian_id,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if columns is not UNSET:
            field_dict["columns"] = columns

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.report_process_column import ReportProcessColumn  # noqa: PLC0415

        d = dict(src_dict)
        report_type = ReportType(d.pop("reportType"))

        name = d.pop("name")

        business_process_appian_id = d.pop("businessProcessAppianId")

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        _columns = d.pop("columns", UNSET)
        columns: list[ReportProcessColumn] | Unset = UNSET
        if _columns is not UNSET:
            columns = []
            for columns_item_data in _columns:
                columns_item = ReportProcessColumn.from_dict(columns_item_data)

                columns.append(columns_item)

        create_process_report_request = cls(
            report_type=report_type,
            name=name,
            business_process_appian_id=business_process_appian_id,
            description=description,
            columns=columns,
        )

        create_process_report_request.additional_properties = d
        return create_process_report_request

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
