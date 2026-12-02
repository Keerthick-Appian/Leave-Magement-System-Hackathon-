from enum import StrEnum


class ProcessStatus(StrEnum):
    CANCELLED = "CANCELLED"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"
    PAUSED = "PAUSED"
    RUNNING = "RUNNING"

    def __str__(self) -> str:
        return str(self.value)
