from enum import StrEnum


class DeploymentCompleteResponseStatus(StrEnum):
    COMPLETED = "COMPLETED"
    COMPLETED_WITH_IMPORT_ERRORS = "COMPLETED_WITH_IMPORT_ERRORS"
    FAILED = "FAILED"

    def __str__(self) -> str:
        return str(self.value)
