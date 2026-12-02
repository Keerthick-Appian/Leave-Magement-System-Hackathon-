from enum import StrEnum


class NodeMultipleInstanceContinueOn(StrEnum):
    ALL_INSTANCES = "ALL_INSTANCES"
    EACH_INSTANCE = "EACH_INSTANCE"
    EXPRESSION = "EXPRESSION"
    FIRST_INSTANCE = "FIRST_INSTANCE"

    def __str__(self) -> str:
        return str(self.value)
