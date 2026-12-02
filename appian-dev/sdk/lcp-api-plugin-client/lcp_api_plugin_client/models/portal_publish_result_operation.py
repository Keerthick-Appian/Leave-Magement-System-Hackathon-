from enum import StrEnum


class PortalPublishResultOperation(StrEnum):
    PUBLISH = "publish"
    UNPUBLISH = "unpublish"

    def __str__(self) -> str:
        return str(self.value)
