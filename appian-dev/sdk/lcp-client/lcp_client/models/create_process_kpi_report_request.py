from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.report_type import ReportType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.count_kpi_definition import CountKPIDefinition
    from ..models.duration_kpi_definition import DurationKPIDefinition


T = TypeVar("T", bound="CreateProcessKPIReportRequest")


@_attrs_define
class CreateProcessKPIReportRequest:
    """Create a report backed by a Business Process with a KPI definition. The KPI definition specifies the type of
    measurement (count or duration) and its subject.

        Attributes:
            report_type (ReportType): Discriminator indicating the type of report.
            name (str): Display name of the report. Must be non-empty, non-blank, and at most 100 characters.
            business_process_appian_id (str): Appian ID of the Business Process that provides the data source.
            kpi_definition (CountKPIDefinition | DurationKPIDefinition): The KPI definition for a Process KPI Report. This
                is a discriminated union — the `kpiType` field determines which measurement type applies.
            description (None | str | Unset): Optional description. Must be at most 250 characters.
    """

    report_type: ReportType
    name: str
    business_process_appian_id: str
    kpi_definition: CountKPIDefinition | DurationKPIDefinition
    description: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.count_kpi_definition import CountKPIDefinition  # noqa: PLC0415

        report_type = self.report_type.value

        name = self.name

        business_process_appian_id = self.business_process_appian_id

        kpi_definition: dict[str, Any]
        if isinstance(self.kpi_definition, CountKPIDefinition):
            kpi_definition = self.kpi_definition.to_dict()
        else:
            kpi_definition = self.kpi_definition.to_dict()

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "reportType": report_type,
                "name": name,
                "businessProcessAppianId": business_process_appian_id,
                "kpiDefinition": kpi_definition,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.count_kpi_definition import CountKPIDefinition  # noqa: PLC0415
        from ..models.duration_kpi_definition import DurationKPIDefinition  # noqa: PLC0415

        d = dict(src_dict)
        report_type = ReportType(d.pop("reportType"))

        name = d.pop("name")

        business_process_appian_id = d.pop("businessProcessAppianId")

        def _parse_kpi_definition(data: object) -> CountKPIDefinition | DurationKPIDefinition:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_report_process_kpi_definition_type_0 = CountKPIDefinition.from_dict(data)

                return componentsschemas_report_process_kpi_definition_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            componentsschemas_report_process_kpi_definition_type_1 = DurationKPIDefinition.from_dict(data)

            return componentsschemas_report_process_kpi_definition_type_1

        kpi_definition = _parse_kpi_definition(d.pop("kpiDefinition"))

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        create_process_kpi_report_request = cls(
            report_type=report_type,
            name=name,
            business_process_appian_id=business_process_appian_id,
            kpi_definition=kpi_definition,
            description=description,
        )

        create_process_kpi_report_request.additional_properties = d
        return create_process_kpi_report_request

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
