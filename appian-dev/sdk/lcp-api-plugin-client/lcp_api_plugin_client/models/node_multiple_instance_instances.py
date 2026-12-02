from enum import StrEnum


class NodeMultipleInstanceInstances(StrEnum):
    ASSIGNEE_COUNT = "ASSIGNEE_COUNT"
    EXPRESSION = "EXPRESSION"
    FIXED_COUNT = "FIXED_COUNT"
    PROCESS_VARIABLE_ITEM_COUNT = "PROCESS_VARIABLE_ITEM_COUNT"
    PROCESS_VARIABLE_VALUE = "PROCESS_VARIABLE_VALUE"

    def __str__(self) -> str:
        return str(self.value)
