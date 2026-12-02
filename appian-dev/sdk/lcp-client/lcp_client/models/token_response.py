from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.token_response_token_type import TokenResponseTokenType
from ..types import UNSET, Unset

T = TypeVar("T", bound="TokenResponse")


@_attrs_define
class TokenResponse:
    """OAuth 2.0 token response containing a new JWT access token and refresh token.

    Token rotation is enforced: the refresh token included in this response replaces
    the one used in the request. The old refresh token is revoked and cannot be reused.

        Attributes:
            access_token (str): JWT access token for authenticating API requests. Include this in the
                Authorization header as 'Bearer {access_token}'.
                 Example: eyJhbGciOiJSUzI1NiIsInR5cCI6IkpXVCJ9....
            token_type (TokenResponseTokenType): Token type. Always 'Bearer' for JWT tokens. Example: Bearer.
            expires_in (int): Access token lifetime in seconds (typically 300 for 5 minutes). Example: 300.
            issued_token_type (None | str | Unset): RFC 8693 issued token type. Present only for token-exchange responses.
                 Example: urn:ietf:params:oauth:token-type:access_token.
            refresh_token (None | str | Unset): New refresh token for obtaining subsequent access tokens. This replaces
                the refresh token used in the request (token rotation).
                 Example: bmV3IHJlZnJlc2ggdG9rZW4gYWZ0ZXIgcm90YXRpb24=.
    """

    access_token: str
    token_type: TokenResponseTokenType
    expires_in: int
    issued_token_type: None | str | Unset = UNSET
    refresh_token: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        access_token = self.access_token

        token_type = self.token_type.value

        expires_in = self.expires_in

        issued_token_type: None | str | Unset
        if isinstance(self.issued_token_type, Unset):
            issued_token_type = UNSET
        else:
            issued_token_type = self.issued_token_type

        refresh_token: None | str | Unset
        if isinstance(self.refresh_token, Unset):
            refresh_token = UNSET
        else:
            refresh_token = self.refresh_token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "access_token": access_token,
                "token_type": token_type,
                "expires_in": expires_in,
            }
        )
        if issued_token_type is not UNSET:
            field_dict["issued_token_type"] = issued_token_type
        if refresh_token is not UNSET:
            field_dict["refresh_token"] = refresh_token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        access_token = d.pop("access_token")

        token_type = TokenResponseTokenType(d.pop("token_type"))

        expires_in = d.pop("expires_in")

        def _parse_issued_token_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        issued_token_type = _parse_issued_token_type(d.pop("issued_token_type", UNSET))

        def _parse_refresh_token(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        refresh_token = _parse_refresh_token(d.pop("refresh_token", UNSET))

        token_response = cls(
            access_token=access_token,
            token_type=token_type,
            expires_in=expires_in,
            issued_token_type=issued_token_type,
            refresh_token=refresh_token,
        )

        token_response.additional_properties = d
        return token_response

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
