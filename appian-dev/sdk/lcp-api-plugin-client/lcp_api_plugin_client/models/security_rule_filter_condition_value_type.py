from enum import StrEnum


class SecurityRuleFilterConditionValueType(StrEnum):
    CONSTANT = "CONSTANT"
    LITERAL = "LITERAL"

    def __str__(self) -> str:
        return str(self.value)
