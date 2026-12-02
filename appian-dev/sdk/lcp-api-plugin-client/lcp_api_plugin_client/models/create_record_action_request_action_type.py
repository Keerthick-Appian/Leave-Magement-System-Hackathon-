from enum import StrEnum


class CreateRecordActionRequestActionType(StrEnum):
    LIST_ACTION = "LIST_ACTION"
    RELATED_ACTION = "RELATED_ACTION"

    def __str__(self) -> str:
        return str(self.value)
