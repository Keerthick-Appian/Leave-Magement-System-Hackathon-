from enum import StrEnum


class ProcessMiningFrequencyMetricCountType(StrEnum):
    CASES = "cases"
    OCCURRENCES = "occurrences"

    def __str__(self) -> str:
        return str(self.value)
