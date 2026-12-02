from enum import StrEnum


class ProcessMiningFollowerOccurrenceMetricCountFormat(StrEnum):
    NUMBER = "number"
    PERCENT = "percent"

    def __str__(self) -> str:
        return str(self.value)
