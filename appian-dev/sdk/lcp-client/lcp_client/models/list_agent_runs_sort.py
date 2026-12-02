from enum import StrEnum


class ListAgentRunsSort(StrEnum):
    ENDTIME = "endTime"
    STARTTIME = "startTime"
    STATUS = "status"
    VALUE_0 = "-startTime"
    VALUE_1 = "+startTime"
    VALUE_2 = "-endTime"
    VALUE_3 = "+endTime"
    VALUE_4 = "-status"
    VALUE_5 = "+status"

    def __str__(self) -> str:
        return str(self.value)
