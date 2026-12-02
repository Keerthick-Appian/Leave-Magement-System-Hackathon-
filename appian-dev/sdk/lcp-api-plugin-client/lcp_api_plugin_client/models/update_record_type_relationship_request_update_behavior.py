from enum import StrEnum


class UpdateRecordTypeRelationshipRequestUpdateBehavior(StrEnum):
    CASCADING = "CASCADING"
    NON_CASCADING = "NON_CASCADING"

    def __str__(self) -> str:
        return str(self.value)
