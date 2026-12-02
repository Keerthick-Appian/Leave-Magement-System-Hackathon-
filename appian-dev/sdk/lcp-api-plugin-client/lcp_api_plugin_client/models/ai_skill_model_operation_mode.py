from enum import StrEnum


class AISkillModelOperationMode(StrEnum):
    MULTIMODAL = "MULTIMODAL"
    TEXT = "TEXT"

    def __str__(self) -> str:
        return str(self.value)
