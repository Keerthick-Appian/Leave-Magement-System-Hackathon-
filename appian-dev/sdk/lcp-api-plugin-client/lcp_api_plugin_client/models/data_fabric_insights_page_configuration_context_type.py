from enum import StrEnum


class DataFabricInsightsPageConfigurationContextType(StrEnum):
    FILTERED = "FILTERED"
    FULL = "FULL"

    def __str__(self) -> str:
        return str(self.value)
