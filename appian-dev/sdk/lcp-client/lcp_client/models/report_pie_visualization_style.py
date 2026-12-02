from enum import StrEnum


class ReportPieVisualizationStyle(StrEnum):
    DONUT = "DONUT"
    PIE = "PIE"

    def __str__(self) -> str:
        return str(self.value)
