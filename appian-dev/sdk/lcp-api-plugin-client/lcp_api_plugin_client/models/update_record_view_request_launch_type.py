from enum import StrEnum


class UpdateRecordViewRequestLaunchType(StrEnum):
    DIALOG = "DIALOG"
    NEW_TAB = "NEW_TAB"
    SAME_TAB = "SAME_TAB"

    def __str__(self) -> str:
        return str(self.value)
