from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.token_request_grant_type import TokenRequestGrantType
from ..types import UNSET, Unset

T = TypeVar("T", bound="TokenRequest")


@_attrs_define
class TokenRequest:
    """OAuth 2.0 token request. Dispatches on grantType per RFC 6749 §3.2.

    The token field carries the credential, interpreted based on grantType:
    - refresh_token: token is the refresh token from a previous token response.
    - api_key: token is a service account API key configured in the Appian site.

        Attributes:
            grant_type (TokenRequestGrantType): The grant type determining how the token field is interpreted.
                - refresh_token: Exchange a refresh token for a new token pair.
                - api_key: Exchange a service account API key for an initial token pair.
                 Example: refresh_token.
            token (str): The credential to exchange. Interpretation depends on grantType:
                - For refresh_token: the refresh token issued in a previous token response.
                - For api_key: the service account API key.
                 Example: dGhpcyBpcyBhIHNhbXBsZSByZWZyZXNoIHRva2Vu.
            username (str | Unset): The username associated with the credential. Required for refresh_token
                grant type. Optional for api_key (derived from the key if omitted).
                 Example: john.doe.
    """

    grant_type: TokenRequestGrantType
    token: str
    username: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        grant_type = self.grant_type.value

        token = self.token

        username = self.username

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "grantType": grant_type,
                "token": token,
            }
        )
        if username is not UNSET:
            field_dict["username"] = username

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        grant_type = TokenRequestGrantType(d.pop("grantType"))

        token = d.pop("token")

        username = d.pop("username", UNSET)

        token_request = cls(
            grant_type=grant_type,
            token=token,
            username=username,
        )

        return token_request
