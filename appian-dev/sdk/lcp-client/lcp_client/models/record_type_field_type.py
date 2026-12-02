from enum import StrEnum


class RecordTypeFieldType(StrEnum):
    BOOLEAN = "boolean"
    DATE = "date"
    DATE_AND_TIME = "date and time"
    DECIMAL = "decimal"
    DOCUMENT = "document"
    EXTRA_LONG_TEXT = "extra long text"
    GROUP = "group"
    INTEGER = "integer"
    LONG_TEXT = "long text"
    TEXT = "text"
    USER = "user"

    def __str__(self) -> str:
        return str(self.value)
