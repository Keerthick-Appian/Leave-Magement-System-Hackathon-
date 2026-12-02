from enum import StrEnum


class RecordViewHeaderType(StrEnum):
    BILLBOARD = "BILLBOARD"
    CARD = "CARD"
    STANDARD = "STANDARD"

    def __str__(self) -> str:
        return str(self.value)
