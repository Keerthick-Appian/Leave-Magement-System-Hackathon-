from enum import StrEnum


class CheckpointStatus(StrEnum):
    ACTIVE = "ACTIVE"
    COMPLETED = "COMPLETED"
    RESTORED = "RESTORED"

    def __str__(self) -> str:
        return str(self.value)
