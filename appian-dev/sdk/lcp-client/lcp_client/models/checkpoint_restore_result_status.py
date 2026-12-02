from enum import StrEnum


class CheckpointRestoreResultStatus(StrEnum):
    FAILED = "FAILED"
    SKIPPED = "SKIPPED"
    SUCCESS = "SUCCESS"

    def __str__(self) -> str:
        return str(self.value)
