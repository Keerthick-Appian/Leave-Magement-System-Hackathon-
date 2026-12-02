from enum import StrEnum


class ProcessStatus(StrEnum):
    ACTIVE = "ACTIVE"
    CANCELED = "CANCELED"
    COMPLETED = "COMPLETED"
    PAUSED = "PAUSED"
    PAUSED_BY_EXCEPTION = "PAUSED_BY_EXCEPTION"
    QUEUED = "QUEUED"
    STOPPED = "STOPPED"
    TERMINATING = "TERMINATING"

    def __str__(self) -> str:
        return str(self.value)
