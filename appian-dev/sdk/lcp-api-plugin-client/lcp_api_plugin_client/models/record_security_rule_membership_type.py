from enum import StrEnum


class RecordSecurityRuleMembershipType(StrEnum):
    COMBINED = "COMBINED"
    FIELDS = "FIELDS"
    GROUPS = "GROUPS"
    MEMBERSHIP_ALL = "MEMBERSHIP_ALL"
    RELATED_RECORDS = "RELATED_RECORDS"

    def __str__(self) -> str:
        return str(self.value)
