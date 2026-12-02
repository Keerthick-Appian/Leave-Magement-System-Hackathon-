from enum import StrEnum


class ProcessModelLaneRunAs(StrEnum):
    DESIGNER = "DESIGNER"
    INITIATOR = "INITIATOR"

    def __str__(self) -> str:
        return str(self.value)
