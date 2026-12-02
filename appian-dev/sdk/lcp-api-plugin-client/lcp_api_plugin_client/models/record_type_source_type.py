from enum import StrEnum


class RecordTypeSourceType(StrEnum):
    DATABASE = "DATABASE"
    PROCESS = "PROCESS"
    SALESFORCE = "SALESFORCE"
    SNOWFLAKE = "SNOWFLAKE"
    WEB_SERVICE = "WEB_SERVICE"

    def __str__(self) -> str:
        return str(self.value)
