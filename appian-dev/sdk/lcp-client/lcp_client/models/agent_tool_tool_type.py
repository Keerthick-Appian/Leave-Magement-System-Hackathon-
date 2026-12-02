from enum import StrEnum


class AgentToolToolType(StrEnum):
    AGENT = "AGENT"
    DOCUMENT = "DOCUMENT"
    DOCUMENT_FOLDER = "DOCUMENT_FOLDER"
    MCP_TOOL = "MCP_TOOL"
    PROCESS = "PROCESS"
    RECORD = "RECORD"
    RULE = "RULE"

    def __str__(self) -> str:
        return str(self.value)
