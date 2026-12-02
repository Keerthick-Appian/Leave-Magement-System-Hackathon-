from enum import StrEnum


class ReportProcessFieldMetadataFieldSource(StrEnum):
    ACTIVITY = "ACTIVITY"
    CASE = "CASE"

    def __str__(self) -> str:
        return str(self.value)
