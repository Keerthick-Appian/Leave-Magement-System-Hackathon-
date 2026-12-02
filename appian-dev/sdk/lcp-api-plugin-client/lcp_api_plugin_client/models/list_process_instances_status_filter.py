from enum import StrEnum


class ListProcessInstancesStatusFilter(StrEnum):
    CANCELLED = "CANCELLED"
    COMPLETED = "COMPLETED"
    PAUSED = "PAUSED"
    RUNNING = "RUNNING"

    def __str__(self) -> str:
        return str(self.value)
