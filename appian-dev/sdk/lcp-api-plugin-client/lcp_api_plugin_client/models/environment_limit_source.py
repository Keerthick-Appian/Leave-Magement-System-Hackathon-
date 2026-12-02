from enum import StrEnum


class EnvironmentLimitSource(StrEnum):
    CONFIGURED = "configured"
    DEFAULT = "default"

    def __str__(self) -> str:
        return str(self.value)
