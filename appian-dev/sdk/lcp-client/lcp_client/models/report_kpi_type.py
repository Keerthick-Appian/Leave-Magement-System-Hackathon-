from enum import StrEnum


class ReportKpiType(StrEnum):
    COUNT = "COUNT"
    DURATION = "DURATION"

    def __str__(self) -> str:
        return str(self.value)
