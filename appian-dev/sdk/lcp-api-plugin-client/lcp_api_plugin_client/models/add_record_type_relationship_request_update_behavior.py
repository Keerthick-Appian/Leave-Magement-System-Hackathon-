from enum import StrEnum


class AddRecordTypeRelationshipRequestUpdateBehavior(StrEnum):
    CASCADING = "CASCADING"
    NON_CASCADING = "NON_CASCADING"

    def __str__(self) -> str:
        return str(self.value)
