from enum import StrEnum


class UpdateUserFilterRequestRelatedRecordSort(StrEnum):
    ASCENDING = "ASCENDING"
    DESCENDING = "DESCENDING"
    UNSORTED = "UNSORTED"

    def __str__(self) -> str:
        return str(self.value)
