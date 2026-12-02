from enum import StrEnum


class RecordPropertySource(StrEnum):
    DEFAULT = "DEFAULT"
    DERIVED = "DERIVED"
    EXPRESSION = "EXPRESSION"
    STATIC = "STATIC"
    TRANSLATION_STRING = "TRANSLATION_STRING"

    def __str__(self) -> str:
        return str(self.value)
