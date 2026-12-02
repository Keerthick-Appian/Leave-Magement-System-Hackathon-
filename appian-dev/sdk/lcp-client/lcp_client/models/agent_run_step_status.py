from enum import StrEnum


class AgentRunStepStatus(StrEnum):
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"
    PENDING = "PENDING"
    RUNNING = "RUNNING"
    SKIPPED = "SKIPPED"

    def __str__(self) -> str:
        return str(self.value)
