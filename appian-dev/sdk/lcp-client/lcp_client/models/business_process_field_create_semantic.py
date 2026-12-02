from enum import StrEnum


class BusinessProcessFieldCreateSemantic(StrEnum):
    ACTION = "ACTION"
    AUTOMATION_TYPE = "AUTOMATION_TYPE"
    CASE_ID = "CASE_ID"
    CATEGORICAL_ATTRIBUTE = "CATEGORICAL_ATTRIBUTE"
    COMPLETE = "COMPLETE"
    DESCRIPTIVE_ATTRIBUTE = "DESCRIPTIVE_ATTRIBUTE"
    EVENT_USER = "EVENT_USER"
    NUMERIC_ATTRIBUTE = "NUMERIC_ATTRIBUTE"
    START = "START"

    def __str__(self) -> str:
        return str(self.value)
