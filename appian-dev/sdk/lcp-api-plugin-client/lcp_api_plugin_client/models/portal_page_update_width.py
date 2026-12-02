from enum import StrEnum


class PortalPageUpdateWidth(StrEnum):
    FULL = "FULL"
    NARROW = "NARROW"
    STANDARD = "STANDARD"
    WIDE = "WIDE"

    def __str__(self) -> str:
        return str(self.value)
