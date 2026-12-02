from enum import StrEnum


class ReportKpiCountSubjectType(StrEnum):
    ACTIVITY = "ACTIVITY"
    ATTRIBUTE = "ATTRIBUTE"
    SEQUENCE = "SEQUENCE"

    def __str__(self) -> str:
        return str(self.value)
