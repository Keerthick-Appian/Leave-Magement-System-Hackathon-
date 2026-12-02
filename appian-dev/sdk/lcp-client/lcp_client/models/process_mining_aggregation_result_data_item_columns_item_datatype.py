from enum import StrEnum


class ProcessMiningAggregationResultDataItemColumnsItemDatatype(StrEnum):
    FLOAT64 = "Float64"
    INT64 = "Int64"
    UTF8 = "Utf8"

    def __str__(self) -> str:
        return str(self.value)
