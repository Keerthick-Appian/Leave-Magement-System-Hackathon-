from enum import StrEnum


class ProcessReportSequenceDurationFilterOperator(StrEnum):
    IS_LONGER_THAN = "IS_LONGER_THAN"
    IS_LONGER_THAN_OR_EQUAL_TO = "IS_LONGER_THAN_OR_EQUAL_TO"
    IS_SHORTER_THAN = "IS_SHORTER_THAN"
    IS_SHORTER_THAN_OR_EQUAL_TO = "IS_SHORTER_THAN_OR_EQUAL_TO"

    def __str__(self) -> str:
        return str(self.value)
