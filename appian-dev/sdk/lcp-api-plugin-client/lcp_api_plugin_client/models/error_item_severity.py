from enum import StrEnum


class ErrorItemSeverity(StrEnum):
    ERROR = "ERROR"
    WARNING = "WARNING"

    def __str__(self) -> str:
        return str(self.value)
