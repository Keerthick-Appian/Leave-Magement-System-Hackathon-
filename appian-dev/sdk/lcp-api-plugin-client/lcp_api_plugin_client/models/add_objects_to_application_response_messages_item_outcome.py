from enum import StrEnum


class AddObjectsToApplicationResponseMessagesItemOutcome(StrEnum):
    FAILED = "failed"
    SKIPPED = "skipped"

    def __str__(self) -> str:
        return str(self.value)
