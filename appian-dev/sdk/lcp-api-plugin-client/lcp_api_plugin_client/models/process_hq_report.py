from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ProcessHQReport")


@_attrs_define
class ProcessHQReport:
    """A Process HQ report: one component — a grid, a chart or a KPI — over one record type, built in the report builder or
    by one of the guided experiences.

    No path serves this schema, for the reason `PhqDashboard` gives: the manifest lists a report under `objectType:
    PHQ_REPORT` and `POST /objects/batch` returns its body. A report is a dashboard's content, not a site page target —
    a page targets the dashboard.

        Attributes:
            uuid (str): The report's unique identifier, assigned by the server. A plain UUID, for the reason a dashboard's
                is — see `PhqDashboard.uuid`. Example: 1d6e84b0-5c27-4a93-8f10-63b7ae2c95df.
            name (str): Display name of the report Example: Cases by status.
            config_json (str): The report's whole configuration, as the JSON string the platform stores: its measures,
                groupings, filters and sort. Opaque and reported verbatim, for the reason `PhqDashboard.configJson` is. Example:
                {"kpi":{"aggregation":"COUNT"},"groupings":["status"]}.
            description (str | Unset): Description of the report Example: Open case count, grouped by status.
            record_type_uuid (str | Unset): UUID of the record type the report reports on. Reported separately from
                `configJson` because it is the one reference a dependency graph needs, and digging it back out of an opaque
                string is not a client's job. Example: _a-0000f020-147f-8000-9bc8-011c48011c48_20412.
            selected_component (str | Unset): Which component the report renders, as the platform's own constant name: GRID,
                PIE, LINE, COLUMN, BAR, AREA, SCATTER, KPI, HEATMAP or PROCESS_KPI. Not declared as an enum, and reported as the
                constant rather than the display label, because Process HQ adds components over time and a label is localized —
                a client keyed to either an exhaustive list or a label would drift. Example: GRID.
            report_source (str | Unset): How the report was authored, as the platform's own constant name: REPORT_BUILDER,
                MULTI_RECORDS_CHAT, GUIDED_EXPERIENCE, DRILL_DOWN or API. Not an enum, for the reason `selectedComponent` is
                not. Example: REPORT_BUILDER.
            config_format_version (int | Unset): The schema version of `configJson`, not a change token — see
                `PhqDashboard.configFormatVersion`. Example: 1.
            version_id (str | Unset): The report's change token, a UUID — see `PhqDashboard.versionId`. Example:
                4f81c2ab-97d5-4e6a-b0d1-2c7e5a91f3b8.
    """

    uuid: str
    name: str
    config_json: str
    description: str | Unset = UNSET
    record_type_uuid: str | Unset = UNSET
    selected_component: str | Unset = UNSET
    report_source: str | Unset = UNSET
    config_format_version: int | Unset = UNSET
    version_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        uuid = self.uuid

        name = self.name

        config_json = self.config_json

        description = self.description

        record_type_uuid = self.record_type_uuid

        selected_component = self.selected_component

        report_source = self.report_source

        config_format_version = self.config_format_version

        version_id = self.version_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "uuid": uuid,
                "name": name,
                "configJson": config_json,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if record_type_uuid is not UNSET:
            field_dict["recordTypeUuid"] = record_type_uuid
        if selected_component is not UNSET:
            field_dict["selectedComponent"] = selected_component
        if report_source is not UNSET:
            field_dict["reportSource"] = report_source
        if config_format_version is not UNSET:
            field_dict["configFormatVersion"] = config_format_version
        if version_id is not UNSET:
            field_dict["versionId"] = version_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        uuid = d.pop("uuid")

        name = d.pop("name")

        config_json = d.pop("configJson")

        description = d.pop("description", UNSET)

        record_type_uuid = d.pop("recordTypeUuid", UNSET)

        selected_component = d.pop("selectedComponent", UNSET)

        report_source = d.pop("reportSource", UNSET)

        config_format_version = d.pop("configFormatVersion", UNSET)

        version_id = d.pop("versionId", UNSET)

        process_hq_report = cls(
            uuid=uuid,
            name=name,
            config_json=config_json,
            description=description,
            record_type_uuid=record_type_uuid,
            selected_component=selected_component,
            report_source=report_source,
            config_format_version=config_format_version,
            version_id=version_id,
        )

        process_hq_report.additional_properties = d
        return process_hq_report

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
