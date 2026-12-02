from enum import StrEnum


class UpdatePortalRequestStyle(StrEnum):
    MERCURY = "MERCURY"
    OXYGEN = "OXYGEN"

    def __str__(self) -> str:
        return str(self.value)
