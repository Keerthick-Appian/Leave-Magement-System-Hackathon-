from enum import StrEnum


class ProcessMiningInsightsJobStatus(StrEnum):
    COMPLETED = "COMPLETED"
    DISCARDED = "DISCARDED"
    EXECUTING = "EXECUTING"
    PENDING = "PENDING"

    def __str__(self) -> str:
        return str(self.value)
