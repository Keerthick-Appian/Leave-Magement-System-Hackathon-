from enum import StrEnum


class ProcessMiningDateBinningDateType(StrEnum):
    ENDDATE = "endDate"
    STARTDATE = "startDate"

    def __str__(self) -> str:
        return str(self.value)
