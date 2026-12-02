from enum import StrEnum


class ReportKpiCountOption(StrEnum):
    CASE = "CASE"
    OCCURRENCE = "OCCURRENCE"

    def __str__(self) -> str:
        return str(self.value)
