from enum import StrEnum


class ReportProcessFieldMetadataDataType(StrEnum):
    NUMBER = "NUMBER"
    TEXT = "TEXT"
    TIMESTAMP = "TIMESTAMP"

    def __str__(self) -> str:
        return str(self.value)
