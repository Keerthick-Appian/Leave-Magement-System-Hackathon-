from enum import StrEnum


class ListProcessesSort(StrEnum):
    COMPLETEDAT = "completedAt"
    CREATEDAT = "createdAt"
    VALUE_0 = "-createdAt"
    VALUE_1 = "+createdAt"
    VALUE_3 = "-completedAt"
    VALUE_4 = "+completedAt"

    def __str__(self) -> str:
        return str(self.value)
