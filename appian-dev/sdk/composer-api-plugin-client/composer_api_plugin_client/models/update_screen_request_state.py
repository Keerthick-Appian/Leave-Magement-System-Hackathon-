from enum import StrEnum


class UpdateScreenRequestState(StrEnum):
    COMPLETED = "completed"
    FAILED = "failed"
    GENERATING = "generating"
    PENDING = "pending"
    VALIDATING = "validating"

    def __str__(self) -> str:
        return str(self.value)
