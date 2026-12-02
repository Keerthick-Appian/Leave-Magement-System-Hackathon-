from enum import StrEnum


class TokenRequestAudience(StrEnum):
    LCP_API = "lcp-api"

    def __str__(self) -> str:
        return str(self.value)
