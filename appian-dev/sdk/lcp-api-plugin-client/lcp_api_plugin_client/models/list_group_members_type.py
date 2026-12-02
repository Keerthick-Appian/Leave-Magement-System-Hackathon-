from enum import StrEnum


class ListGroupMembersType(StrEnum):
    ALL = "ALL"
    GROUP = "group"
    USER = "user"

    def __str__(self) -> str:
        return str(self.value)
