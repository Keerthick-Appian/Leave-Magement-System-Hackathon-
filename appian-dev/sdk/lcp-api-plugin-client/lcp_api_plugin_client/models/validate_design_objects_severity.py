from enum import StrEnum


class ValidateDesignObjectsSeverity(StrEnum):
    HIGH = "HIGH"
    MEDIUM = "MEDIUM"

    def __str__(self) -> str:
        return str(self.value)
