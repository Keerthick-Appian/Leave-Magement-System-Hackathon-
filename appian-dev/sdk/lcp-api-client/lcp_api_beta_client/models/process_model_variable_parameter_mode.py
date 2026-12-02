from enum import StrEnum


class ProcessModelVariableParameterMode(StrEnum):
    INPUT = "INPUT"
    INPUT_OUTPUT = "INPUT_OUTPUT"
    OUTPUT = "OUTPUT"

    def __str__(self) -> str:
        return str(self.value)
