from enum import StrEnum


class GetStaticChecksObjectTypesItem(StrEnum):
    CONNECTED_SYSTEM = "CONNECTED_SYSTEM"
    CONSTANT = "CONSTANT"
    DATA_STORE = "DATA_STORE"
    DATA_TYPE = "DATA_TYPE"
    DECISION = "DECISION"
    DOCUMENT = "DOCUMENT"
    EXPRESSION_RULE = "EXPRESSION_RULE"
    FOLDER = "FOLDER"
    GROUP = "GROUP"
    INTEGRATION = "INTEGRATION"
    INTERFACE = "INTERFACE"
    PORTAL = "PORTAL"
    PROCESS_MODEL = "PROCESS_MODEL"
    RECORD_TYPE = "RECORD_TYPE"
    SITE = "SITE"
    WEB_API = "WEB_API"

    def __str__(self) -> str:
        return str(self.value)
