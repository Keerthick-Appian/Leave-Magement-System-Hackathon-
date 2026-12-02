from enum import StrEnum


class ProcessReportActivityFilterOperator(StrEnum):
    DOES_NOT_END_WITH_ANY = "DOES_NOT_END_WITH_ANY"
    DOES_NOT_INCLUDE_ANY = "DOES_NOT_INCLUDE_ANY"
    DOES_NOT_START_WITH_ANY = "DOES_NOT_START_WITH_ANY"
    ENDS_WITH_ANY = "ENDS_WITH_ANY"
    INCLUDES_ALL = "INCLUDES_ALL"
    STARTS_WITH_ANY = "STARTS_WITH_ANY"

    def __str__(self) -> str:
        return str(self.value)
