from enum import StrEnum


class TokenRequestGrantType(StrEnum):
    API_KEY = "api_key"
    REFRESH_TOKEN = "refresh_token"

    def __str__(self) -> str:
        return str(self.value)
