from enum import StrEnum


class ReportTimeFilterConfigTimeRangePeriod(StrEnum):
    ALL_TIME = "ALL_TIME"
    CUSTOM = "CUSTOM"
    LAST_12_MONTHS = "LAST_12_MONTHS"
    LAST_1_MONTH = "LAST_1_MONTH"
    LAST_3_MONTHS = "LAST_3_MONTHS"
    LAST_6_MONTHS = "LAST_6_MONTHS"
    LAST_7_DAYS = "LAST_7_DAYS"
    YEAR_TO_DATE = "YEAR_TO_DATE"

    def __str__(self) -> str:
        return str(self.value)
