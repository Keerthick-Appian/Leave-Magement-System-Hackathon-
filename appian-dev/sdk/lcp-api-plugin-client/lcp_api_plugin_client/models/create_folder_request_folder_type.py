from enum import StrEnum


class CreateFolderRequestFolderType(StrEnum):
    DOCUMENT_FOLDER = "DOCUMENT_FOLDER"
    PROCESS_MODEL_FOLDER = "PROCESS_MODEL_FOLDER"
    RULES_FOLDER = "RULES_FOLDER"

    def __str__(self) -> str:
        return str(self.value)
