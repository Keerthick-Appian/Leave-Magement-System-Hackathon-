from enum import StrEnum


class WebApiRequestBodyType(StrEnum):
    BINARY = "BINARY"
    MULTIPART = "MULTIPART"
    NONE = "NONE"

    def __str__(self) -> str:
        return str(self.value)
