from enum import StrEnum


class ProcessInstanceDetailsStatus(StrEnum):
    ACTIVE = "ACTIVE"
    CANCELLED = "CANCELLED"
    COMPLETED = "COMPLETED"
    PAUSED = "PAUSED"
    PAUSED_BY_EXCEPTION = "PAUSED_BY_EXCEPTION"
    UNKNOWN = "UNKNOWN"

    def __str__(self) -> str:
        return str(self.value)
