from enum import StrEnum


class ProcessHistoryRowDom(StrEnum):
    PP = "pp"
    PV = "pv"
    TP = "tp"

    def __str__(self) -> str:
        return str(self.value)
