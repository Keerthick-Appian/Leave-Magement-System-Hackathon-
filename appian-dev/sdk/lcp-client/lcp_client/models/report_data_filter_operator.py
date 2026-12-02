from enum import StrEnum


class ReportDataFilterOperator(StrEnum):
    BETWEEN = "BETWEEN"
    ENDS_WITH = "ENDS_WITH"
    EQUALS = "EQUALS"
    GREATER_THAN = "GREATER_THAN"
    GREATER_THAN_OR_EQUAL = "GREATER_THAN_OR_EQUAL"
    IN = "IN"
    INCLUDES = "INCLUDES"
    IN_THE_LAST = "IN_THE_LAST"
    IN_THE_NEXT = "IN_THE_NEXT"
    IS_NULL = "IS_NULL"
    IS_THIS = "IS_THIS"
    LESS_THAN = "LESS_THAN"
    LESS_THAN_OR_EQUAL = "LESS_THAN_OR_EQUAL"
    NOT_ENDS_WITH = "NOT_ENDS_WITH"
    NOT_EQUALS = "NOT_EQUALS"
    NOT_IN = "NOT_IN"
    NOT_INCLUDES = "NOT_INCLUDES"
    NOT_NULL = "NOT_NULL"
    NOT_STARTS_WITH = "NOT_STARTS_WITH"
    STARTS_WITH = "STARTS_WITH"

    def __str__(self) -> str:
        return str(self.value)
