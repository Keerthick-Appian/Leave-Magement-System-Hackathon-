from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.report_type import ReportType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.report_area_visualization import ReportAreaVisualization
    from ..models.report_bar_visualization import ReportBarVisualization
    from ..models.report_column import ReportColumn
    from ..models.report_column_visualization import ReportColumnVisualization
    from ..models.report_dataset_data_config import ReportDatasetDataConfig
    from ..models.report_grid_visualization import ReportGridVisualization
    from ..models.report_heatmap_visualization import ReportHeatmapVisualization
    from ..models.report_kpi_visualization import ReportKpiVisualization
    from ..models.report_line_visualization import ReportLineVisualization
    from ..models.report_pie_visualization import ReportPieVisualization
    from ..models.report_process_diagram_visualization import ReportProcessDiagramVisualization
    from ..models.report_scatter_visualization import ReportScatterVisualization


T = TypeVar("T", bound="DatasetReport")


@_attrs_define
class DatasetReport:
    """A report backed by a Record Type dataset. Returned by all GET endpoints to represent Reports whose reportType is
    DATASET. Sub-resources (columns, dataConfig, visualization) are only included when requested via ?expand=.

        Attributes:
            report_type (ReportType): Discriminator indicating the type of report.
            appian_id (str): Unique identifier for this report.
            name (str): Display name of the report.
            record_type_appian_id (str): Appian ID of the Record Type that provides the data source.
            description (None | str | Unset): Human-readable description of the report's purpose.
            created_by (str | Unset): Username of the user who created this report.
            created_at (datetime.datetime | Unset): Timestamp when this report was created (ISO 8601).
            updated_by (str | Unset): Username of the user who last modified this report.
            updated_at (datetime.datetime | Unset): Timestamp of the last modification (ISO 8601).
            columns (list[ReportColumn] | None | Unset): Column configuration (included when expand=columns).
            data_config (ReportDatasetDataConfig | Unset):
            visualization (ReportAreaVisualization | ReportBarVisualization | ReportColumnVisualization |
                ReportGridVisualization | ReportHeatmapVisualization | ReportKpiVisualization | ReportLineVisualization |
                ReportPieVisualization | ReportProcessDiagramVisualization | ReportScatterVisualization | Unset): Visualization
                configuration for a Dataset or Process Report. This is a thin oneOf parent with only the discriminator property
                — see ADR-APAPI-0002 (Option 5). ReportChartDisplayBase and ReportStandardChartBase exist solely for conformance
                testing. Each concrete visualization type is flat and redeclares all inherited properties.
    """

    report_type: ReportType
    appian_id: str
    name: str
    record_type_appian_id: str
    description: None | str | Unset = UNSET
    created_by: str | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    updated_by: str | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    columns: list[ReportColumn] | None | Unset = UNSET
    data_config: ReportDatasetDataConfig | Unset = UNSET
    visualization: (
        ReportAreaVisualization
        | ReportBarVisualization
        | ReportColumnVisualization
        | ReportGridVisualization
        | ReportHeatmapVisualization
        | ReportKpiVisualization
        | ReportLineVisualization
        | ReportPieVisualization
        | ReportProcessDiagramVisualization
        | ReportScatterVisualization
        | Unset
    ) = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.report_area_visualization import ReportAreaVisualization  # noqa: PLC0415
        from ..models.report_bar_visualization import ReportBarVisualization  # noqa: PLC0415
        from ..models.report_column_visualization import ReportColumnVisualization  # noqa: PLC0415
        from ..models.report_grid_visualization import ReportGridVisualization  # noqa: PLC0415
        from ..models.report_heatmap_visualization import ReportHeatmapVisualization  # noqa: PLC0415
        from ..models.report_kpi_visualization import ReportKpiVisualization  # noqa: PLC0415
        from ..models.report_line_visualization import ReportLineVisualization  # noqa: PLC0415
        from ..models.report_pie_visualization import ReportPieVisualization  # noqa: PLC0415
        from ..models.report_scatter_visualization import ReportScatterVisualization  # noqa: PLC0415

        report_type = self.report_type.value

        appian_id = self.appian_id

        name = self.name

        record_type_appian_id = self.record_type_appian_id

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

        columns: list[dict[str, Any]] | None | Unset
        if isinstance(self.columns, Unset):
            columns = UNSET
        elif isinstance(self.columns, list):
            columns = []
            for columns_type_0_item_data in self.columns:
                columns_type_0_item = columns_type_0_item_data.to_dict()
                columns.append(columns_type_0_item)

        else:
            columns = self.columns

        data_config: dict[str, Any] | Unset = UNSET
        if not isinstance(self.data_config, Unset):
            data_config = self.data_config.to_dict()

        visualization: dict[str, Any] | Unset
        if isinstance(self.visualization, Unset):
            visualization = UNSET
        elif isinstance(self.visualization, ReportGridVisualization):
            visualization = self.visualization.to_dict()
        elif isinstance(self.visualization, ReportPieVisualization):
            visualization = self.visualization.to_dict()
        elif isinstance(self.visualization, ReportLineVisualization):
            visualization = self.visualization.to_dict()
        elif isinstance(self.visualization, ReportColumnVisualization):
            visualization = self.visualization.to_dict()
        elif isinstance(self.visualization, ReportBarVisualization):
            visualization = self.visualization.to_dict()
        elif isinstance(self.visualization, ReportAreaVisualization):
            visualization = self.visualization.to_dict()
        elif isinstance(self.visualization, ReportScatterVisualization):
            visualization = self.visualization.to_dict()
        elif isinstance(self.visualization, ReportKpiVisualization):
            visualization = self.visualization.to_dict()
        elif isinstance(self.visualization, ReportHeatmapVisualization):
            visualization = self.visualization.to_dict()
        else:
            visualization = self.visualization.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "reportType": report_type,
                "appianId": appian_id,
                "name": name,
                "recordTypeAppianId": record_type_appian_id,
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
        if columns is not UNSET:
            field_dict["columns"] = columns
        if data_config is not UNSET:
            field_dict["dataConfig"] = data_config
        if visualization is not UNSET:
            field_dict["visualization"] = visualization

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.report_area_visualization import ReportAreaVisualization  # noqa: PLC0415
        from ..models.report_bar_visualization import ReportBarVisualization  # noqa: PLC0415
        from ..models.report_column import ReportColumn  # noqa: PLC0415
        from ..models.report_column_visualization import ReportColumnVisualization  # noqa: PLC0415
        from ..models.report_dataset_data_config import ReportDatasetDataConfig  # noqa: PLC0415
        from ..models.report_grid_visualization import ReportGridVisualization  # noqa: PLC0415
        from ..models.report_heatmap_visualization import ReportHeatmapVisualization  # noqa: PLC0415
        from ..models.report_kpi_visualization import ReportKpiVisualization  # noqa: PLC0415
        from ..models.report_line_visualization import ReportLineVisualization  # noqa: PLC0415
        from ..models.report_pie_visualization import ReportPieVisualization  # noqa: PLC0415
        from ..models.report_process_diagram_visualization import ReportProcessDiagramVisualization  # noqa: PLC0415
        from ..models.report_scatter_visualization import ReportScatterVisualization  # noqa: PLC0415

        d = dict(src_dict)
        report_type = ReportType(d.pop("reportType"))

        appian_id = d.pop("appianId")

        name = d.pop("name")

        record_type_appian_id = d.pop("recordTypeAppianId")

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

        def _parse_columns(data: object) -> list[ReportColumn] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                columns_type_0 = []
                _columns_type_0 = data
                for columns_type_0_item_data in _columns_type_0:
                    columns_type_0_item = ReportColumn.from_dict(columns_type_0_item_data)

                    columns_type_0.append(columns_type_0_item)

                return columns_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ReportColumn] | None | Unset, data)

        columns = _parse_columns(d.pop("columns", UNSET))

        _data_config = d.pop("dataConfig", UNSET)
        data_config: ReportDatasetDataConfig | Unset
        if isinstance(_data_config, Unset):
            data_config = UNSET
        else:
            data_config = ReportDatasetDataConfig.from_dict(_data_config)

        def _parse_visualization(
            data: object,
        ) -> (
            ReportAreaVisualization
            | ReportBarVisualization
            | ReportColumnVisualization
            | ReportGridVisualization
            | ReportHeatmapVisualization
            | ReportKpiVisualization
            | ReportLineVisualization
            | ReportPieVisualization
            | ReportProcessDiagramVisualization
            | ReportScatterVisualization
            | Unset
        ):
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_report_visualization_type_0 = ReportGridVisualization.from_dict(data)

                return componentsschemas_report_visualization_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_report_visualization_type_1 = ReportPieVisualization.from_dict(data)

                return componentsschemas_report_visualization_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_report_visualization_type_2 = ReportLineVisualization.from_dict(data)

                return componentsschemas_report_visualization_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_report_visualization_type_3 = ReportColumnVisualization.from_dict(data)

                return componentsschemas_report_visualization_type_3
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_report_visualization_type_4 = ReportBarVisualization.from_dict(data)

                return componentsschemas_report_visualization_type_4
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_report_visualization_type_5 = ReportAreaVisualization.from_dict(data)

                return componentsschemas_report_visualization_type_5
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_report_visualization_type_6 = ReportScatterVisualization.from_dict(data)

                return componentsschemas_report_visualization_type_6
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_report_visualization_type_7 = ReportKpiVisualization.from_dict(data)

                return componentsschemas_report_visualization_type_7
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_report_visualization_type_8 = ReportHeatmapVisualization.from_dict(data)

                return componentsschemas_report_visualization_type_8
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            componentsschemas_report_visualization_type_9 = ReportProcessDiagramVisualization.from_dict(data)

            return componentsschemas_report_visualization_type_9

        visualization = _parse_visualization(d.pop("visualization", UNSET))

        dataset_report = cls(
            report_type=report_type,
            appian_id=appian_id,
            name=name,
            record_type_appian_id=record_type_appian_id,
            description=description,
            created_by=created_by,
            created_at=created_at,
            updated_by=updated_by,
            updated_at=updated_at,
            columns=columns,
            data_config=data_config,
            visualization=visualization,
        )

        dataset_report.additional_properties = d
        return dataset_report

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
