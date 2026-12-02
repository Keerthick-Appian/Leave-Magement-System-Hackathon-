from enum import StrEnum


class UpdateCustomRecordFieldRequestCalculationType(StrEnum):
    REAL_TIME = "REAL_TIME"
    SYNC_TIME = "SYNC_TIME"

    def __str__(self) -> str:
        return str(self.value)
