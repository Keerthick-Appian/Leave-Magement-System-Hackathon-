from enum import StrEnum


class ProcessModelExecutionEnvironment(StrEnum):
    AUTOSCALE = "AUTOSCALE"
    CLASSIC = "CLASSIC"

    def __str__(self) -> str:
        return str(self.value)
