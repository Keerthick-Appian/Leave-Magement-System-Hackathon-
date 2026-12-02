from enum import StrEnum


class AgentParameterDefinitionVariableType(StrEnum):
    USER_CONFIGURED_INPUT = "USER_CONFIGURED_INPUT"
    USER_CONFIGURED_OUTPUT = "USER_CONFIGURED_OUTPUT"

    def __str__(self) -> str:
        return str(self.value)
