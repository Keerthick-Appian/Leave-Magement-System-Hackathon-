from enum import StrEnum


class NodeEventProducerType(StrEnum):
    SEND_MESSAGE = "SEND_MESSAGE"
    TERMINATE = "TERMINATE"

    def __str__(self) -> str:
        return str(self.value)
