from enum import StrEnum


class NodeTypeSchemaCategory(StrEnum):
    ACTIVITY = "activity"
    EVENT = "event"
    GATEWAY = "gateway"

    def __str__(self) -> str:
        return str(self.value)
