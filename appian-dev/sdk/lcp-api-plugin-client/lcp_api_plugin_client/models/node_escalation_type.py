from enum import StrEnum


class NodeEscalationType(StrEnum):
    EVENT_PRODUCER = "EVENT_PRODUCER"
    NOTIFY = "NOTIFY"
    PRIORITY = "PRIORITY"
    REASSIGN = "REASSIGN"

    def __str__(self) -> str:
        return str(self.value)
