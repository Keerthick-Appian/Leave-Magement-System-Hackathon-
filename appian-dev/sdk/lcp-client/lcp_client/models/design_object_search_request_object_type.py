from enum import StrEnum


class DesignObjectSearchRequestObjectType(StrEnum):
    RECORD_TYPE = "RECORD_TYPE"

    def __str__(self) -> str:
        return str(self.value)
