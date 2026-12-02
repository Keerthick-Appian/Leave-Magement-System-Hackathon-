from enum import StrEnum


class PortalStyle(StrEnum):
    MERCURY = "MERCURY"
    OXYGEN = "OXYGEN"

    def __str__(self) -> str:
        return str(self.value)
