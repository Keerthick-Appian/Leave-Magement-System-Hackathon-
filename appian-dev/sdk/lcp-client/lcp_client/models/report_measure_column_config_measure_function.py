from enum import StrEnum


class ReportMeasureColumnConfigMeasureFunction(StrEnum):
    AVG = "AVG"
    COUNT = "COUNT"
    DISTINCT_COUNT = "DISTINCT_COUNT"
    MAX = "MAX"
    MIN = "MIN"
    SUM = "SUM"

    def __str__(self) -> str:
        return str(self.value)
