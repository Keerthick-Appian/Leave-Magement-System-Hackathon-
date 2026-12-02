from enum import StrEnum


class RecordUiSecurityMode(StrEnum):
    EXPRESSION = "EXPRESSION"
    RULES = "RULES"

    def __str__(self) -> str:
        return str(self.value)
