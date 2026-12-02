from enum import StrEnum


class ProcessReportSequenceFilterOperator(StrEnum):
    DOES_NOT_INCLUDE = "DOES_NOT_INCLUDE"
    INCLUDES = "INCLUDES"

    def __str__(self) -> str:
        return str(self.value)
