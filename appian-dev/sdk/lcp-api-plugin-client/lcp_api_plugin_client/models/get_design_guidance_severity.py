from enum import StrEnum


class GetDesignGuidanceSeverity(StrEnum):
    HIGH = "HIGH"
    MEDIUM = "MEDIUM"

    def __str__(self) -> str:
        return str(self.value)
