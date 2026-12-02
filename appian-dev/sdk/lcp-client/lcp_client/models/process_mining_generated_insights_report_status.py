from enum import StrEnum


class ProcessMiningGeneratedInsightsReportStatus(StrEnum):
    COMPLETED = "COMPLETED"
    DISCARDED = "DISCARDED"
    EXECUTING = "EXECUTING"
    PENDING = "PENDING"

    def __str__(self) -> str:
        return str(self.value)
