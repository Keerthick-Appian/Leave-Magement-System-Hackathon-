from enum import StrEnum


class DurationKPIDefinitionUnitOption(StrEnum):
    DAYS_AND_HOURS = "DAYS_AND_HOURS"
    DETECT_AUTOMATICALLY = "DETECT_AUTOMATICALLY"
    HOURS_AND_MINUTES = "HOURS_AND_MINUTES"
    MINUTES_AND_SECONDS = "MINUTES_AND_SECONDS"
    MONTHS_AND_WEEKS = "MONTHS_AND_WEEKS"
    WEEKS_AND_DAYS = "WEEKS_AND_DAYS"
    YEARS_AND_MONTHS = "YEARS_AND_MONTHS"

    def __str__(self) -> str:
        return str(self.value)
