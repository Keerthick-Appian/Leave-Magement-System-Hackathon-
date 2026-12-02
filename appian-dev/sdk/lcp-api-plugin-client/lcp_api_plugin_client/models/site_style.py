from enum import StrEnum


class SiteStyle(StrEnum):
    HELIUM = "HELIUM"
    MERCURY = "MERCURY"
    OXYGEN = "OXYGEN"

    def __str__(self) -> str:
        return str(self.value)
