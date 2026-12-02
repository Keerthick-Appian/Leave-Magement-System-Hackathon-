from enum import StrEnum


class NodeTypeSummaryAssignment(StrEnum):
    ATTENDED_ONLY = "ATTENDED_ONLY"
    ATTENDED_OR_UNATTENDED = "ATTENDED_OR_UNATTENDED"
    UNATTENDED_ONLY = "UNATTENDED_ONLY"

    def __str__(self) -> str:
        return str(self.value)
