from enum import StrEnum


class ReportProcessSequenceType(StrEnum):
    DIRECT = "DIRECT"
    INDIRECT = "INDIRECT"

    def __str__(self) -> str:
        return str(self.value)
