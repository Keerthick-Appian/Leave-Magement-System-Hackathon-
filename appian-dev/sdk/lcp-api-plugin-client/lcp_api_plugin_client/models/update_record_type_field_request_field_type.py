from enum import StrEnum


class UpdateRecordTypeFieldRequestFieldType(StrEnum):
    BOOLEAN = "BOOLEAN"
    DATE = "DATE"
    DATETIME = "DATETIME"
    DECIMAL = "DECIMAL"
    DOCUMENT = "DOCUMENT"
    EXTRA_LONG_TEXT = "EXTRA_LONG_TEXT"
    GROUP = "GROUP"
    INTEGER = "INTEGER"
    NUMBER = "NUMBER"
    TEXT = "TEXT"
    USER = "USER"

    def __str__(self) -> str:
        return str(self.value)
