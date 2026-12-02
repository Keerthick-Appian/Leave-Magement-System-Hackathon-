from enum import StrEnum


class ApplicationContentReferenceWriteObjectType(StrEnum):
    AI_AGENT = "AI_AGENT"
    CONNECTED_SYSTEM = "CONNECTED_SYSTEM"
    CONSTANT = "CONSTANT"
    DATA_STORE = "DATA_STORE"
    DOCUMENT = "DOCUMENT"
    EXPRESSION_RULE = "EXPRESSION_RULE"
    FOLDER = "FOLDER"
    GROUP = "GROUP"
    INTEGRATION = "INTEGRATION"
    INTERFACE = "INTERFACE"
    PROCESS_MODEL = "PROCESS_MODEL"
    RECORD_TYPE = "RECORD_TYPE"
    SITE = "SITE"
    WEB_API = "WEB_API"

    def __str__(self) -> str:
        return str(self.value)
