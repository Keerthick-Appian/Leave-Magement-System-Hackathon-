from enum import StrEnum


class CheckpointObjectType(StrEnum):
    AIAGENT = "AiAgent"
    CONNECTEDSYSTEM = "ConnectedSystem"
    CONSTANT = "Constant"
    EXPRESSIONRULE = "ExpressionRule"
    INTEGRATION = "Integration"
    INTERFACE = "Interface"
    PROCESSMODEL = "ProcessModel"
    RECORDTYPE = "RecordType"
    ROBOTICTASK = "RoboticTask"
    SITE = "Site"
    WEBAPI = "WebApi"

    def __str__(self) -> str:
        return str(self.value)
