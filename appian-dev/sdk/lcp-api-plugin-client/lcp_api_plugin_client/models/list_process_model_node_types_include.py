from enum import StrEnum


class ListProcessModelNodeTypesInclude(StrEnum):
    SCHEMAS = "schemas"

    def __str__(self) -> str:
        return str(self.value)
