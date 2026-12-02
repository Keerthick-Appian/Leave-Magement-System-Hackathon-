from enum import StrEnum


class DatabaseTableSummarySourceType(StrEnum):
    TABLE = "TABLE"
    VIEW = "VIEW"

    def __str__(self) -> str:
        return str(self.value)
