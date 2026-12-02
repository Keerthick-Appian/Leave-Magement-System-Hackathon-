from enum import StrEnum


class QueryDocumentRequestMode(StrEnum):
    SPREADSHEET = "spreadsheet"
    TEXT = "text"
    VISUAL = "visual"

    def __str__(self) -> str:
        return str(self.value)
