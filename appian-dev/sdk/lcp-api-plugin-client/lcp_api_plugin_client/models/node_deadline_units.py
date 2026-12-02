from enum import StrEnum


class NodeDeadlineUnits(StrEnum):
    DAYS = "DAYS"
    HOURS = "HOURS"
    MINUTES = "MINUTES"
    MONTHS = "MONTHS"
    WEEKS = "WEEKS"

    def __str__(self) -> str:
        return str(self.value)
