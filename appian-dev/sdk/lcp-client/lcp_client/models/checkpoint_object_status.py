from enum import StrEnum


class CheckpointObjectStatus(StrEnum):
    EXISTS = "EXISTS"
    INACCESSIBLE = "INACCESSIBLE"

    def __str__(self) -> str:
        return str(self.value)
