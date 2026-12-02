from enum import StrEnum


class UpdateProcessModelRequestCleanupAction(StrEnum):
    AUTO_ARCHIVE = "AUTO_ARCHIVE"
    AUTO_DELETE = "AUTO_DELETE"
    NO_CLEANUP = "NO_CLEANUP"
    SYSTEM_DEFAULT = "SYSTEM_DEFAULT"

    def __str__(self) -> str:
        return str(self.value)
