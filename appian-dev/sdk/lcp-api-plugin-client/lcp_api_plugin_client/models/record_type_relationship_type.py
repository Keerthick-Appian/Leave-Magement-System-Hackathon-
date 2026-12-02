from enum import StrEnum


class RecordTypeRelationshipType(StrEnum):
    MANY_TO_MANY = "MANY_TO_MANY"
    MANY_TO_ONE = "MANY_TO_ONE"
    ONE_TO_MANY = "ONE_TO_MANY"
    ONE_TO_ONE = "ONE_TO_ONE"

    def __str__(self) -> str:
        return str(self.value)
