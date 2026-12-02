from enum import StrEnum


class NodeAssignmentRunAs(StrEnum):
    DESIGNER = "DESIGNER"
    INITIATOR = "INITIATOR"

    def __str__(self) -> str:
        return str(self.value)
