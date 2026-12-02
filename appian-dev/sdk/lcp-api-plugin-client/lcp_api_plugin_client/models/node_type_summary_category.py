from enum import StrEnum


class NodeTypeSummaryCategory(StrEnum):
    ACTIVITY = "activity"
    EVENT = "event"
    GATEWAY = "gateway"

    def __str__(self) -> str:
        return str(self.value)
