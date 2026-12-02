from enum import StrEnum


class ListApplicationFoldersFolderType(StrEnum):
    COMMUNITY = "COMMUNITY"
    DOCUMENT_FOLDER = "DOCUMENT_FOLDER"
    KNOWLEDGE_CENTER = "KNOWLEDGE_CENTER"
    PROCESS_MODEL_FOLDER = "PROCESS_MODEL_FOLDER"
    RULES_FOLDER = "RULES_FOLDER"

    def __str__(self) -> str:
        return str(self.value)
