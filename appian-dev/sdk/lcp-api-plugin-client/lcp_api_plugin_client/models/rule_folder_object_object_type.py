from enum import StrEnum


class RuleFolderObjectObjectType(StrEnum):
    CONSTANT = "CONSTANT"
    DECISION = "DECISION"
    EXPRESSION_RULE = "EXPRESSION_RULE"
    INTEGRATION = "INTEGRATION"
    INTERFACE = "INTERFACE"
    UNKNOWN = "UNKNOWN"

    def __str__(self) -> str:
        return str(self.value)
