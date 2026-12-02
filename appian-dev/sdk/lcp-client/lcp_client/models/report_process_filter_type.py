from enum import StrEnum


class ReportProcessFilterType(StrEnum):
    ACTIVITY = "ACTIVITY"
    ACTIVITY_DURATION = "ACTIVITY_DURATION"
    ATTRIBUTE = "ATTRIBUTE"
    CASE_DURATION = "CASE_DURATION"
    SEQUENCE = "SEQUENCE"
    SEQUENCE_DURATION = "SEQUENCE_DURATION"

    def __str__(self) -> str:
        return str(self.value)
