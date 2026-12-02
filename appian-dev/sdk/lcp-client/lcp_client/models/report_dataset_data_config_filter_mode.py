from enum import StrEnum


class ReportDatasetDataConfigFilterMode(StrEnum):
    AND = "AND"
    OR = "OR"

    def __str__(self) -> str:
        return str(self.value)
