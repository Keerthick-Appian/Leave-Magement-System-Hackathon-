from enum import StrEnum


class ReportReferenceLineStyle(StrEnum):
    DASH = "DASH"
    DASHDOT = "DASHDOT"
    DOT = "DOT"
    SHORTDASH = "SHORTDASH"
    SOLID = "SOLID"

    def __str__(self) -> str:
        return str(self.value)
