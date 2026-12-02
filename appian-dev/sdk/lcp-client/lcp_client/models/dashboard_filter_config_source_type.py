from enum import StrEnum


class DashboardFilterConfigSourceType(StrEnum):
    MINING_PROCESS = "MINING_PROCESS"
    RECORD_TYPE = "RECORD_TYPE"

    def __str__(self) -> str:
        return str(self.value)
