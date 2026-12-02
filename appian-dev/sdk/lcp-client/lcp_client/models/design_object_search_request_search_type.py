from enum import StrEnum


class DesignObjectSearchRequestSearchType(StrEnum):
    SEMANTIC = "SEMANTIC"

    def __str__(self) -> str:
        return str(self.value)
