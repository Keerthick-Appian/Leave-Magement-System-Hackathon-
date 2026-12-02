from enum import StrEnum


class ReportKpiTrendDirection(StrEnum):
    DECREASING = "DECREASING"
    INCREASING = "INCREASING"

    def __str__(self) -> str:
        return str(self.value)
