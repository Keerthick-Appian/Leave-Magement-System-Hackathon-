from enum import StrEnum


class ObjectBatchRequestIncludeSectionsItem(StrEnum):
    ACTIONS = "actions"
    FIELDS = "fields"
    SECURITY = "security"
    TEST_CASES = "test-cases"
    USER_FILTERS = "user-filters"
    VIEWS = "views"

    def __str__(self) -> str:
        return str(self.value)
