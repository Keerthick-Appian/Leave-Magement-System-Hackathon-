from enum import StrEnum


class ReportComplexColorSchemeColorScheme(StrEnum):
    BERRY = "BERRY"
    BLUE_ORANGE = "BLUE_ORANGE"
    CLASSIC = "CLASSIC"
    GREEN_RED = "GREEN_RED"
    MIDNIGHT = "MIDNIGHT"
    MOSS = "MOSS"
    OCEAN = "OCEAN"
    PARACHUTE = "PARACHUTE"
    RAINFOREST = "RAINFOREST"
    SUNSET = "SUNSET"

    def __str__(self) -> str:
        return str(self.value)
