from enum import StrEnum


class ReportUserFilterConfigType(StrEnum):
    BOOLEAN = "Boolean"
    DATE = "Date"
    DATETIME = "Datetime"
    DECIMAL = "Decimal"
    GROUP = "Group"
    INTEGER = "Integer"
    TEXT = "Text"
    USER = "User"

    def __str__(self) -> str:
        return str(self.value)
