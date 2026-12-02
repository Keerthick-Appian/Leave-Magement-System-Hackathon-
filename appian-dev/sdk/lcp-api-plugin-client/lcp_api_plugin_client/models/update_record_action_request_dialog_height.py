from enum import StrEnum


class UpdateRecordActionRequestDialogHeight(StrEnum):
    AUTO = "AUTO"
    EXTRA_TALL = "EXTRA_TALL"
    FIT = "FIT"
    MEDIUM = "MEDIUM"
    SHORT = "SHORT"
    TALL = "TALL"

    def __str__(self) -> str:
        return str(self.value)
