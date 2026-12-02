from enum import StrEnum


class ReportPieVisualizationSeriesLabelStyle(StrEnum):
    LEGEND = "LEGEND"
    NONE = "NONE"
    ON_CHART = "ON_CHART"

    def __str__(self) -> str:
        return str(self.value)
