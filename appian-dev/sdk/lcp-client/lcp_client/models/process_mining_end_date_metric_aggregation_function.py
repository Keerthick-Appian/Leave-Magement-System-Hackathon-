from enum import StrEnum


class ProcessMiningEndDateMetricAggregationFunction(StrEnum):
    MAX = "max"
    MEAN = "mean"
    MEDIAN = "median"
    MIN = "min"
    SUM = "sum"

    def __str__(self) -> str:
        return str(self.value)
