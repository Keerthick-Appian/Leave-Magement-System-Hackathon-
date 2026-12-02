from enum import StrEnum


class AutomationItemStatus(StrEnum):
    COMPLETED = "completed"
    DRAFT = "draft"

    def __str__(self) -> str:
        return str(self.value)
