from enum import StrEnum


class ReportKpiDurationSubjectType(StrEnum):
    ACTIVITY = "ACTIVITY"
    CASE = "CASE"
    SEQUENCE = "SEQUENCE"

    def __str__(self) -> str:
        return str(self.value)
