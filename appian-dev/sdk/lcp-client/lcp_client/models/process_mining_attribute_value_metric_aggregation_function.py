from enum import StrEnum


class ProcessMiningAttributeValueMetricAggregationFunction(StrEnum):
    MAX = "max"
    MEAN = "mean"
    MEDIAN = "median"
    MIN = "min"
    SUM = "sum"

    def __str__(self) -> str:
        return str(self.value)
