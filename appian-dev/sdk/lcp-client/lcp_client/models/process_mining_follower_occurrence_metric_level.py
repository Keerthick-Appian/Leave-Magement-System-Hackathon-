from enum import StrEnum


class ProcessMiningFollowerOccurrenceMetricLevel(StrEnum):
    ACTIVITY = "activity"
    CASE = "case"

    def __str__(self) -> str:
        return str(self.value)
