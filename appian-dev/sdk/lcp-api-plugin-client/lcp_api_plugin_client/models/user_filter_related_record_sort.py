from enum import StrEnum


class UserFilterRelatedRecordSort(StrEnum):
    ASCENDING = "ASCENDING"
    DESCENDING = "DESCENDING"
    UNSORTED = "UNSORTED"

    def __str__(self) -> str:
        return str(self.value)
