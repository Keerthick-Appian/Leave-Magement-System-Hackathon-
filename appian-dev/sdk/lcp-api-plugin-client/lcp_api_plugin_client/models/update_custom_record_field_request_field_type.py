from enum import StrEnum


class UpdateCustomRecordFieldRequestFieldType(StrEnum):
    BOOLEAN = "BOOLEAN"
    DATE = "DATE"
    DATETIME = "DATETIME"
    DECIMAL = "DECIMAL"
    DOCUMENT = "DOCUMENT"
    GROUP = "GROUP"
    INTEGER = "INTEGER"
    NUMBER = "NUMBER"
    TEXT = "TEXT"
    TIME = "TIME"
    USER = "USER"

    def __str__(self) -> str:
        return str(self.value)
