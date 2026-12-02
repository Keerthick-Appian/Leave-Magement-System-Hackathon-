from enum import StrEnum


class QueryRecordTypeRequestFilterOperator(StrEnum):
    BETWEEN = "between"
    ENDS_WITH = "ends with"
    IN = "in"
    INCLUDES = "includes"
    IS_NULL = "is null"
    NOT_ENDS_WITH = "not ends with"
    NOT_IN = "not in"
    NOT_INCLUDES = "not includes"
    NOT_NULL = "not null"
    NOT_STARTS_WITH = "not starts with"
    STARTS_WITH = "starts with"
    VALUE_0 = "="
    VALUE_1 = "<>"
    VALUE_2 = ">"
    VALUE_3 = ">="
    VALUE_4 = "<"
    VALUE_5 = "<="

    def __str__(self) -> str:
        return str(self.value)
