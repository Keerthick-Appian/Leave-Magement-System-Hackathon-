from enum import StrEnum


class DeploymentOpenResponseStatus(StrEnum):
    IN_PROGRESS = "IN_PROGRESS"

    def __str__(self) -> str:
        return str(self.value)
