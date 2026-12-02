from enum import StrEnum


class CreateUserRequestUserType(StrEnum):
    BASIC = "BASIC"
    SYS_ADMIN = "SYS_ADMIN"

    def __str__(self) -> str:
        return str(self.value)
