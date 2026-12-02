from enum import StrEnum


class ReportProcessDataConfigQueryType(StrEnum):
    ACTIVITYQUERY = "activityQuery"
    CASEQUERY = "caseQuery"

    def __str__(self) -> str:
        return str(self.value)
