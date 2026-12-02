from enum import StrEnum


class ReportConditionalColorOperator(StrEnum):
    DEFAULT = "DEFAULT"
    GREATER_THAN = "GREATER_THAN"

    def __str__(self) -> str:
        return str(self.value)
