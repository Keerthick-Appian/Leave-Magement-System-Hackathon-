from enum import StrEnum


class TokenRequestSubjectTokenType(StrEnum):
    URNAPPIANTOKEN_TYPEAPI_KEY = "urn:appian:token-type:api-key"
    URNAPPIANTOKEN_TYPESESSION = "urn:appian:token-type:session"
    URNIETFPARAMSOAUTHTOKEN_TYPEREFRESH_TOKEN = "urn:ietf:params:oauth:token-type:refresh_token"

    def __str__(self) -> str:
        return str(self.value)
