from enum import StrEnum


class ListRecordTypesCapabilities(StrEnum):
    SQL = "sql"

    def __str__(self) -> str:
        return str(self.value)
