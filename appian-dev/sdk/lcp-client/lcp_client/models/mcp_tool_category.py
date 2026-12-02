from enum import StrEnum


class MCPToolCategory(StrEnum):
    INVOKEAGENT = "invokeAgent"
    INVOKEEXPRESSIONRULE = "invokeExpressionRule"
    INVOKEPROCESSMODEL = "invokeProcessModel"
    QUERYBUSINESSPROCESSES = "queryBusinessProcesses"
    QUERYDATAFABRIC = "queryDataFabric"

    def __str__(self) -> str:
        return str(self.value)
