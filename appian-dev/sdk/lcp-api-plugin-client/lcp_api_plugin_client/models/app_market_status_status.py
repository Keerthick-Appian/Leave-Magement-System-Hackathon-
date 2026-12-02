from enum import StrEnum


class AppMarketStatusStatus(StrEnum):
    AHEAD_OF_APP_MARKET = "AHEAD_OF_APP_MARKET"
    UNKNOWN = "UNKNOWN"
    UPDATE_AVAILABLE = "UPDATE_AVAILABLE"
    UPDATE_REQUIRES_NEWER_APPIAN = "UPDATE_REQUIRES_NEWER_APPIAN"
    UP_TO_DATE = "UP_TO_DATE"

    def __str__(self) -> str:
        return str(self.value)
