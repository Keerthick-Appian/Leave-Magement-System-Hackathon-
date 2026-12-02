from enum import StrEnum


class ProcessReportAttributeFilterOperator(StrEnum):
    IN = "IN"
    NOT_IN = "NOT_IN"

    def __str__(self) -> str:
        return str(self.value)
