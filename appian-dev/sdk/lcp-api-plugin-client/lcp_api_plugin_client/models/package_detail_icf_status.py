from enum import StrEnum


class PackageDetailIcfStatus(StrEnum):
    IS_RECOMMENDED = "IS_RECOMMENDED"
    NOT_PRESENT = "NOT_PRESENT"
    OUTDATED = "OUTDATED"
    UP_TO_DATE = "UP_TO_DATE"

    def __str__(self) -> str:
        return str(self.value)
