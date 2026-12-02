from enum import StrEnum


class UpdateSiteRequestLayout(StrEnum):
    HEADER_BAR = "HEADER_BAR"
    SIDEBAR = "SIDEBAR"

    def __str__(self) -> str:
        return str(self.value)
