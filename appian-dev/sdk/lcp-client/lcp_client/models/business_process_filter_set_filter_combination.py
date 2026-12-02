from enum import StrEnum


class BusinessProcessFilterSetFilterCombination(StrEnum):
    AND = "AND"
    OR = "OR"

    def __str__(self) -> str:
        return str(self.value)
