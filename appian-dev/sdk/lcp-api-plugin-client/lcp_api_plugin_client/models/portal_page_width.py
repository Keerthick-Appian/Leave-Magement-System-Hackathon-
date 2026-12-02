from enum import StrEnum


class PortalPageWidth(StrEnum):
    FULL = "FULL"
    NARROW = "NARROW"
    STANDARD = "STANDARD"
    WIDE = "WIDE"

    def __str__(self) -> str:
        return str(self.value)
