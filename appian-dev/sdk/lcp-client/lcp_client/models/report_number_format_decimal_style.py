from enum import StrEnum


class ReportNumberFormatDecimalStyle(StrEnum):
    COMMA = "COMMA"
    PERIOD = "PERIOD"

    def __str__(self) -> str:
        return str(self.value)
