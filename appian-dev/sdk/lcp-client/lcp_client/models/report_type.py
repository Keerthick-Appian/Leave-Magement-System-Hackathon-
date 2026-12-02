from enum import StrEnum


class ReportType(StrEnum):
    DATASET = "DATASET"
    PROCESS = "PROCESS"
    PROCESS_KPI = "PROCESS_KPI"

    def __str__(self) -> str:
        return str(self.value)
