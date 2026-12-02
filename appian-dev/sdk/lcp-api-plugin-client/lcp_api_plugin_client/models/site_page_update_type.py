from enum import StrEnum


class SitePageUpdateType(StrEnum):
    ACTION = "ACTION"
    DATA_FABRIC_INSIGHTS = "DATA_FABRIC_INSIGHTS"
    INTERFACE = "INTERFACE"
    PAGE_GROUP = "PAGE_GROUP"
    PHQ_DASHBOARD = "PHQ_DASHBOARD"
    RECORD_LIST = "RECORD_LIST"
    TASK_REPORT = "TASK_REPORT"
    TEMPO_REPORT = "TEMPO_REPORT"
    UNKNOWN = "UNKNOWN"

    def __str__(self) -> str:
        return str(self.value)
