from enum import StrEnum


class DiscoverBusinessProcessCasesSort(StrEnum):
    VALUE_0 = "+caseId"
    VALUE_1 = "-caseId"
    VALUE_10 = "+eventDuration"
    VALUE_11 = "-eventDuration"
    VALUE_12 = "+waitingDuration"
    VALUE_13 = "-waitingDuration"
    VALUE_2 = "+caseName"
    VALUE_3 = "-caseName"
    VALUE_4 = "+start"
    VALUE_5 = "-start"
    VALUE_6 = "+end"
    VALUE_7 = "-end"
    VALUE_8 = "+duration"
    VALUE_9 = "-duration"

    def __str__(self) -> str:
        return str(self.value)
