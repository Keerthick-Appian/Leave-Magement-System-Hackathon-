from enum import StrEnum


class RecordActionActionType(StrEnum):
    LIST_ACTION = "LIST_ACTION"
    RELATED_ACTION = "RELATED_ACTION"

    def __str__(self) -> str:
        return str(self.value)
