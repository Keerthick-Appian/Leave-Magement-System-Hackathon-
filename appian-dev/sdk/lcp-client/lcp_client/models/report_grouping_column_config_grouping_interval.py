from enum import StrEnum


class ReportGroupingColumnConfigGroupingInterval(StrEnum):
    AUTO = "AUTO"
    DATE = "DATE"
    DATE_SHORT_TEXT = "DATE_SHORT_TEXT"
    DATE_TEXT = "DATE_TEXT"
    DAY_OF_MONTH = "DAY_OF_MONTH"
    HOUR = "HOUR"
    HOUR_OF_DAY = "HOUR_OF_DAY"
    MINUTE = "MINUTE"
    MINUTE_OF_HOUR = "MINUTE_OF_HOUR"
    MONTH = "MONTH"
    MONTH_DATE = "MONTH_DATE"
    MONTH_OF_YEAR = "MONTH_OF_YEAR"
    MONTH_OF_YEAR_SHORT_TEXT = "MONTH_OF_YEAR_SHORT_TEXT"
    MONTH_OF_YEAR_TEXT = "MONTH_OF_YEAR_TEXT"
    MONTH_SHORT_TEXT = "MONTH_SHORT_TEXT"
    MONTH_TEXT = "MONTH_TEXT"
    YEAR = "YEAR"

    def __str__(self) -> str:
        return str(self.value)
