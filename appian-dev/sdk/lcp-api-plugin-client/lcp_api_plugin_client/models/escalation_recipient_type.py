from enum import StrEnum


class EscalationRecipientType(StrEnum):
    ACTOR = "ACTOR"
    EXPRESSION = "EXPRESSION"
    FUNCTION = "FUNCTION"
    GROUP = "GROUP"
    USER = "USER"

    def __str__(self) -> str:
        return str(self.value)
