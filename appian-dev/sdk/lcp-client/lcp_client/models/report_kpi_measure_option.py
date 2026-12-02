from enum import StrEnum


class ReportKpiMeasureOption(StrEnum):
    AVERAGE = "AVERAGE"
    MEDIAN = "MEDIAN"
    SUM = "SUM"

    def __str__(self) -> str:
        return str(self.value)
