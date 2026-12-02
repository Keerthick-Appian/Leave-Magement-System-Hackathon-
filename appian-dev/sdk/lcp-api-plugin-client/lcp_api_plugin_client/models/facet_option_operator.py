from enum import StrEnum


class FacetOptionOperator(StrEnum):
    BETWEEN = "BETWEEN"
    EQUALS = "EQUALS"
    NOT_EQUALS = "NOT_EQUALS"

    def __str__(self) -> str:
        return str(self.value)
