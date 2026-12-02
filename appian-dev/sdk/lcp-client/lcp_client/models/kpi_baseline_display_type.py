from enum import StrEnum


class KPIBaselineDisplayType(StrEnum):
    BOTH_DIFFERENCE_AND_PERCENT = "BOTH_DIFFERENCE_AND_PERCENT"
    DIFFERENCE = "DIFFERENCE"
    DIFFERENCE_AS_PERCENT = "DIFFERENCE_AS_PERCENT"

    def __str__(self) -> str:
        return str(self.value)
