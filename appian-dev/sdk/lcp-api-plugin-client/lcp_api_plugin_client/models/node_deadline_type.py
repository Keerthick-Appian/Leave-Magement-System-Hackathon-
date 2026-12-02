from enum import StrEnum


class NodeDeadlineType(StrEnum):
    ABSOLUTE = "ABSOLUTE"
    NONE = "NONE"
    RELATIVE = "RELATIVE"

    def __str__(self) -> str:
        return str(self.value)
