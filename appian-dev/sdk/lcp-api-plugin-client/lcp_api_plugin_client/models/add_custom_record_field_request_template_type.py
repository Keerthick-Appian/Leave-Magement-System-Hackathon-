from enum import StrEnum


class AddCustomRecordFieldRequestTemplateType(StrEnum):
    NONE = "NONE"

    def __str__(self) -> str:
        return str(self.value)
