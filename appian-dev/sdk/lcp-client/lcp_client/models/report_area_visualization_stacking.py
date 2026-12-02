from enum import StrEnum


class ReportAreaVisualizationStacking(StrEnum):
    NONE = "NONE"
    NORMAL = "NORMAL"
    PERCENT_TO_TOTAL = "PERCENT_TO_TOTAL"

    def __str__(self) -> str:
        return str(self.value)
