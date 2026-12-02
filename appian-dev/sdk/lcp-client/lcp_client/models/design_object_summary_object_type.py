from enum import StrEnum


class DesignObjectSummaryObjectType(StrEnum):
    AGENT = "Agent"
    EXPRESSIONRULE = "ExpressionRule"
    PROCESSMODEL = "ProcessModel"

    def __str__(self) -> str:
        return str(self.value)
