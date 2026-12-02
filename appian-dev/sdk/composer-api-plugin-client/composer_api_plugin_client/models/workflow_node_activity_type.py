from enum import StrEnum


class WorkflowNodeActivityType(StrEnum):
    AI = "ai"
    AI_AGENT = "ai_agent"
    GENERAL = "general"
    INTEGRATION = "integration"
    RPA = "rpa"
    USERTASK = "userTask"

    def __str__(self) -> str:
        return str(self.value)
