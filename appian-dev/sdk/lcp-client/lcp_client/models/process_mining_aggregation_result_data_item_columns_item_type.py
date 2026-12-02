from enum import StrEnum


class ProcessMiningAggregationResultDataItemColumnsItemType(StrEnum):
    GROUPING = "grouping"
    RESULT = "result"

    def __str__(self) -> str:
        return str(self.value)
