from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.report_type import ReportType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.count_kpi_definition import CountKPIDefinition
    from ..models.duration_kpi_definition import DurationKPIDefinition
    from ..models.process_report_activity_duration_filter import ProcessReportActivityDurationFilter
    from ..models.process_report_activity_filter import ProcessReportActivityFilter
    from ..models.process_report_attribute_filter import ProcessReportAttributeFilter
    from ..models.process_report_case_duration_filter import ProcessReportCaseDurationFilter
    from ..models.process_report_sequence_duration_filter import ProcessReportSequenceDurationFilter
    from ..models.process_report_sequence_filter import ProcessReportSequenceFilter


T = TypeVar("T", bound="ProcessKPIReport")


@_attrs_define
class ProcessKPIReport:
    """A report backed by a Business Process whose visualization is a KPI definition. Returned by all GET endpoints to
    represent Reports whose reportType is PROCESS_KPI.  Sub-resources (kpiDefinition, processDataFilters) are only
    included when requested via ?expand=.

        Attributes:
            report_type (ReportType): Discriminator indicating the type of report.
            appian_id (str): Unique identifier for this report.
            name (str): Display name of the report.
            business_process_appian_id (str): Appian ID of the Business Process that provides the data source for this
                Report.
            description (None | str | Unset): Human-readable description of the report's purpose.
            created_by (str | Unset): Username of the user who created this report.
            created_at (datetime.datetime | Unset): Timestamp when this report was created (ISO 8601).
            updated_by (str | Unset): Username of the user who last modified this report.
            updated_at (datetime.datetime | Unset): Timestamp of the last modification (ISO 8601).
            kpi_definition (CountKPIDefinition | DurationKPIDefinition | Unset): The KPI definition for a Process KPI
                Report. This is a discriminated union — the `kpiType` field determines which measurement type applies.
            process_data_filters (list[ProcessReportActivityDurationFilter | ProcessReportActivityFilter |
                ProcessReportAttributeFilter | ProcessReportCaseDurationFilter | ProcessReportSequenceDurationFilter |
                ProcessReportSequenceFilter] | None | Unset): Process filters constraining which cases are included in the KPI
                (included when expand=processDataFilters).
            omitted_subresources (list[str] | Unset): Sub-resources that were requested via expand but are omitted from the
                response because the caller
                lacks required privileges (for example, if kpiDefinition is requested but the caller lacks
                Business Process Viewer access).
                Empty when no sub-resources were omitted.
    """

    report_type: ReportType
    appian_id: str
    name: str
    business_process_appian_id: str
    description: None | str | Unset = UNSET
    created_by: str | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    updated_by: str | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    kpi_definition: CountKPIDefinition | DurationKPIDefinition | Unset = UNSET
    process_data_filters: (
        list[
            ProcessReportActivityDurationFilter
            | ProcessReportActivityFilter
            | ProcessReportAttributeFilter
            | ProcessReportCaseDurationFilter
            | ProcessReportSequenceDurationFilter
            | ProcessReportSequenceFilter
        ]
        | None
        | Unset
    ) = UNSET
    omitted_subresources: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.count_kpi_definition import CountKPIDefinition  # noqa: PLC0415
        from ..models.process_report_activity_duration_filter import ProcessReportActivityDurationFilter  # noqa: PLC0415
        from ..models.process_report_activity_filter import ProcessReportActivityFilter  # noqa: PLC0415
        from ..models.process_report_attribute_filter import ProcessReportAttributeFilter  # noqa: PLC0415
        from ..models.process_report_case_duration_filter import ProcessReportCaseDurationFilter  # noqa: PLC0415
        from ..models.process_report_sequence_filter import ProcessReportSequenceFilter  # noqa: PLC0415

        report_type = self.report_type.value

        appian_id = self.appian_id

        name = self.name

        business_process_appian_id = self.business_process_appian_id

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        created_by = self.created_by

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        updated_by = self.updated_by

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        kpi_definition: dict[str, Any] | Unset
        if isinstance(self.kpi_definition, Unset):
            kpi_definition = UNSET
        elif isinstance(self.kpi_definition, CountKPIDefinition):
            kpi_definition = self.kpi_definition.to_dict()
        else:
            kpi_definition = self.kpi_definition.to_dict()

        process_data_filters: list[dict[str, Any]] | None | Unset
        if isinstance(self.process_data_filters, Unset):
            process_data_filters = UNSET
        elif isinstance(self.process_data_filters, list):
            process_data_filters = []
            for process_data_filters_type_0_item_data in self.process_data_filters:
                process_data_filters_type_0_item: dict[str, Any]
                if isinstance(process_data_filters_type_0_item_data, ProcessReportAttributeFilter):
                    process_data_filters_type_0_item = process_data_filters_type_0_item_data.to_dict()
                elif isinstance(process_data_filters_type_0_item_data, ProcessReportActivityFilter):
                    process_data_filters_type_0_item = process_data_filters_type_0_item_data.to_dict()
                elif isinstance(process_data_filters_type_0_item_data, ProcessReportSequenceFilter):
                    process_data_filters_type_0_item = process_data_filters_type_0_item_data.to_dict()
                elif isinstance(process_data_filters_type_0_item_data, ProcessReportCaseDurationFilter):
                    process_data_filters_type_0_item = process_data_filters_type_0_item_data.to_dict()
                elif isinstance(process_data_filters_type_0_item_data, ProcessReportActivityDurationFilter):
                    process_data_filters_type_0_item = process_data_filters_type_0_item_data.to_dict()
                else:
                    process_data_filters_type_0_item = process_data_filters_type_0_item_data.to_dict()

                process_data_filters.append(process_data_filters_type_0_item)

        else:
            process_data_filters = self.process_data_filters

        omitted_subresources: list[str] | Unset = UNSET
        if not isinstance(self.omitted_subresources, Unset):
            omitted_subresources = self.omitted_subresources

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "reportType": report_type,
                "appianId": appian_id,
                "name": name,
                "businessProcessAppianId": business_process_appian_id,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if created_by is not UNSET:
            field_dict["createdBy"] = created_by
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if updated_by is not UNSET:
            field_dict["updatedBy"] = updated_by
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at
        if kpi_definition is not UNSET:
            field_dict["kpiDefinition"] = kpi_definition
        if process_data_filters is not UNSET:
            field_dict["processDataFilters"] = process_data_filters
        if omitted_subresources is not UNSET:
            field_dict["omittedSubresources"] = omitted_subresources

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.count_kpi_definition import CountKPIDefinition  # noqa: PLC0415
        from ..models.duration_kpi_definition import DurationKPIDefinition  # noqa: PLC0415
        from ..models.process_report_activity_duration_filter import ProcessReportActivityDurationFilter  # noqa: PLC0415
        from ..models.process_report_activity_filter import ProcessReportActivityFilter  # noqa: PLC0415
        from ..models.process_report_attribute_filter import ProcessReportAttributeFilter  # noqa: PLC0415
        from ..models.process_report_case_duration_filter import ProcessReportCaseDurationFilter  # noqa: PLC0415
        from ..models.process_report_sequence_duration_filter import ProcessReportSequenceDurationFilter  # noqa: PLC0415
        from ..models.process_report_sequence_filter import ProcessReportSequenceFilter  # noqa: PLC0415

        d = dict(src_dict)
        report_type = ReportType(d.pop("reportType"))

        appian_id = d.pop("appianId")

        name = d.pop("name")

        business_process_appian_id = d.pop("businessProcessAppianId")

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        created_by = d.pop("createdBy", UNSET)

        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at, Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)

        updated_by = d.pop("updatedBy", UNSET)

        _updated_at = d.pop("updatedAt", UNSET)
        updated_at: datetime.datetime | Unset
        if isinstance(_updated_at, Unset):
            updated_at = UNSET
        else:
            updated_at = datetime.datetime.fromisoformat(_updated_at)

        def _parse_kpi_definition(data: object) -> CountKPIDefinition | DurationKPIDefinition | Unset:
            if isinstance(data, Unset):
                return data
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

        kpi_definition = _parse_kpi_definition(d.pop("kpiDefinition", UNSET))

        def _parse_process_data_filters(
            data: object,
        ) -> (
            list[
                ProcessReportActivityDurationFilter
                | ProcessReportActivityFilter
                | ProcessReportAttributeFilter
                | ProcessReportCaseDurationFilter
                | ProcessReportSequenceDurationFilter
                | ProcessReportSequenceFilter
            ]
            | None
            | Unset
        ):
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                process_data_filters_type_0 = []
                _process_data_filters_type_0 = data
                for process_data_filters_type_0_item_data in _process_data_filters_type_0:

                    def _parse_process_data_filters_type_0_item(
                        data: object,
                    ) -> (
                        ProcessReportActivityDurationFilter
                        | ProcessReportActivityFilter
                        | ProcessReportAttributeFilter
                        | ProcessReportCaseDurationFilter
                        | ProcessReportSequenceDurationFilter
                        | ProcessReportSequenceFilter
                    ):
                        try:
                            if not isinstance(data, dict):
                                raise TypeError()
                            componentsschemas_report_process_filter_type_0 = ProcessReportAttributeFilter.from_dict(
                                data
                            )

                            return componentsschemas_report_process_filter_type_0
                        except (TypeError, ValueError, AttributeError, KeyError):
                            pass
                        try:
                            if not isinstance(data, dict):
                                raise TypeError()
                            componentsschemas_report_process_filter_type_1 = ProcessReportActivityFilter.from_dict(data)

                            return componentsschemas_report_process_filter_type_1
                        except (TypeError, ValueError, AttributeError, KeyError):
                            pass
                        try:
                            if not isinstance(data, dict):
                                raise TypeError()
                            componentsschemas_report_process_filter_type_2 = ProcessReportSequenceFilter.from_dict(data)

                            return componentsschemas_report_process_filter_type_2
                        except (TypeError, ValueError, AttributeError, KeyError):
                            pass
                        try:
                            if not isinstance(data, dict):
                                raise TypeError()
                            componentsschemas_report_process_filter_type_3 = ProcessReportCaseDurationFilter.from_dict(
                                data
                            )

                            return componentsschemas_report_process_filter_type_3
                        except (TypeError, ValueError, AttributeError, KeyError):
                            pass
                        try:
                            if not isinstance(data, dict):
                                raise TypeError()
                            componentsschemas_report_process_filter_type_4 = (
                                ProcessReportActivityDurationFilter.from_dict(data)
                            )

                            return componentsschemas_report_process_filter_type_4
                        except (TypeError, ValueError, AttributeError, KeyError):
                            pass
                        if not isinstance(data, dict):
                            raise TypeError()
                        componentsschemas_report_process_filter_type_5 = ProcessReportSequenceDurationFilter.from_dict(
                            data
                        )

                        return componentsschemas_report_process_filter_type_5

                    process_data_filters_type_0_item = _parse_process_data_filters_type_0_item(
                        process_data_filters_type_0_item_data
                    )

                    process_data_filters_type_0.append(process_data_filters_type_0_item)

                return process_data_filters_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                list[
                    ProcessReportActivityDurationFilter
                    | ProcessReportActivityFilter
                    | ProcessReportAttributeFilter
                    | ProcessReportCaseDurationFilter
                    | ProcessReportSequenceDurationFilter
                    | ProcessReportSequenceFilter
                ]
                | None
                | Unset,
                data,
            )

        process_data_filters = _parse_process_data_filters(d.pop("processDataFilters", UNSET))

        omitted_subresources = cast(list[str], d.pop("omittedSubresources", UNSET))

        process_kpi_report = cls(
            report_type=report_type,
            appian_id=appian_id,
            name=name,
            business_process_appian_id=business_process_appian_id,
            description=description,
            created_by=created_by,
            created_at=created_at,
            updated_by=updated_by,
            updated_at=updated_at,
            kpi_definition=kpi_definition,
            process_data_filters=process_data_filters,
            omitted_subresources=omitted_subresources,
        )

        process_kpi_report.additional_properties = d
        return process_kpi_report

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
