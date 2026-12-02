from enum import StrEnum


class ExecutedDdlOutcome(StrEnum):
    FAILED = "failed"
    RAN = "ran"

    def __str__(self) -> str:
        return str(self.value)
