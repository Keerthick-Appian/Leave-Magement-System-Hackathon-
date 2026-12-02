from enum import StrEnum


class RecordTypeRelationshipDetailUpdateBehavior(StrEnum):
    CASCADING = "CASCADING"
    NON_CASCADING = "NON_CASCADING"

    def __str__(self) -> str:
        return str(self.value)
