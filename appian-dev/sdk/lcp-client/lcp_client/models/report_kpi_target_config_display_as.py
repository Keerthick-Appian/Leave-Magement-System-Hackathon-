from enum import StrEnum


class ReportKpiTargetConfigDisplayAs(StrEnum):
    DELTA = "DELTA"
    DELTA_AS_PERCENT = "DELTA_AS_PERCENT"
    PERCENT_TO_TARGET = "PERCENT_TO_TARGET"

    def __str__(self) -> str:
        return str(self.value)
