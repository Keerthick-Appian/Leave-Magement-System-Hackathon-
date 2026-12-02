from enum import StrEnum


class ExecutedDdlOperation(StrEnum):
    ADDCOLUMN = "addColumn"
    CREATETABLE = "createTable"
    DROPCOLUMN = "dropColumn"

    def __str__(self) -> str:
        return str(self.value)
