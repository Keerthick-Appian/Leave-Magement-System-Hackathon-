from enum import StrEnum


class ReportNumberFormatThousandsSeparator(StrEnum):
    APOSTROPHE = "APOSTROPHE"
    COMMA = "COMMA"
    NONE = "NONE"
    PERIOD = "PERIOD"
    SPACE = "SPACE"

    def __str__(self) -> str:
        return str(self.value)
