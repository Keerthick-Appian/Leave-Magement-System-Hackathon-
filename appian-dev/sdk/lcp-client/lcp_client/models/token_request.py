from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.token_request_audience import TokenRequestAudience
from ..models.token_request_grant_type import TokenRequestGrantType
from ..models.token_request_subject_token_type import TokenRequestSubjectTokenType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.authorization_detail import AuthorizationDetail


T = TypeVar("T", bound="TokenRequest")


@_attrs_define
class TokenRequest:
    """RFC 8693 token exchange request. Always uses the token-exchange grant type.
    The subject_token_type determines the exchange behavior:
    - urn:appian:token-type:api-key: Exchange an API key for a JWT with tool claims.
    - urn:ietf:params:oauth:token-type:refresh_token: Exchange a refresh token for
      a new token pair.
    - urn:ietf:params:oauth:grant-type:token-exchange: RFC 8693 token exchange.
      Uses subject_token, subject_token_type, client_id, and audience.

        Attributes:
            grant_type (TokenRequestGrantType): Must be urn:ietf:params:oauth:grant-type:token-exchange (RFC 8693).
                 Example: urn:ietf:params:oauth:grant-type:token-exchange.
            client_id (str): Client identifier. Identifies the calling service.
                 Example: customer-mcp-server.
            subject_token (str): The token to exchange. Interpretation depends on subject_token_type:
                - For urn:appian:token-type:api-key: the service account API key.
                - For urn:ietf:params:oauth:token-type:refresh_token: the refresh token
                  from a previous token response.
                - For urn:appian:token-type:session: the session ID.
                 Example: my-api-key-or-refresh-token.
            subject_token_type (TokenRequestSubjectTokenType): The type of the subject token, determining the exchange
                behavior:
                - urn:appian:token-type:api-key: Initial authentication via API key.
                  authorization_details may specify requested tool URNs.
                - urn:ietf:params:oauth:token-type:refresh_token: Token refresh.
                - urn:appian:token-type:session: Session-based exchange.
                 Example: urn:appian:token-type:api-key.
            authorization_details (list[AuthorizationDetail] | Unset): RFC 9396 authorization details. Used when
                subject_token_type is
                urn:appian:token-type:api-key to specify requested tool capability URNs.
                LCP filters these against instance configuration and returns the enabled
                subset in the JWT.
            audience (TokenRequestAudience | Unset): The intended recipient of the issued token.
                Required for session-based token exchange.
                 Example: lcp-api.
            username (str | Unset): The username of the user to run as when refreshing.
                Required when subject_token_type is urn:ietf:params:oauth:token-type:refresh_token.
                 Example: svc.account.
    """

    grant_type: TokenRequestGrantType
    client_id: str
    subject_token: str
    subject_token_type: TokenRequestSubjectTokenType
    authorization_details: list[AuthorizationDetail] | Unset = UNSET
    audience: TokenRequestAudience | Unset = UNSET
    username: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        grant_type = self.grant_type.value

        client_id = self.client_id

        subject_token = self.subject_token

        subject_token_type = self.subject_token_type.value

        authorization_details: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.authorization_details, Unset):
            authorization_details = []
            for authorization_details_item_data in self.authorization_details:
                authorization_details_item = authorization_details_item_data.to_dict()
                authorization_details.append(authorization_details_item)

        audience: str | Unset = UNSET
        if not isinstance(self.audience, Unset):
            audience = self.audience.value

        username = self.username

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "grant_type": grant_type,
                "client_id": client_id,
                "subject_token": subject_token,
                "subject_token_type": subject_token_type,
            }
        )
        if authorization_details is not UNSET:
            field_dict["authorization_details"] = authorization_details
        if audience is not UNSET:
            field_dict["audience"] = audience
        if username is not UNSET:
            field_dict["username"] = username

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.authorization_detail import AuthorizationDetail  # noqa: PLC0415

        d = dict(src_dict)
        grant_type = TokenRequestGrantType(d.pop("grant_type"))

        client_id = d.pop("client_id")

        subject_token = d.pop("subject_token")

        subject_token_type = TokenRequestSubjectTokenType(d.pop("subject_token_type"))

        _authorization_details = d.pop("authorization_details", UNSET)
        authorization_details: list[AuthorizationDetail] | Unset = UNSET
        if _authorization_details is not UNSET:
            authorization_details = []
            for authorization_details_item_data in _authorization_details:
                authorization_details_item = AuthorizationDetail.from_dict(authorization_details_item_data)

                authorization_details.append(authorization_details_item)

        _audience = d.pop("audience", UNSET)
        audience: TokenRequestAudience | Unset
        if isinstance(_audience, Unset):
            audience = UNSET
        else:
            audience = TokenRequestAudience(_audience)

        username = d.pop("username", UNSET)

        token_request = cls(
            grant_type=grant_type,
            client_id=client_id,
            subject_token=subject_token,
            subject_token_type=subject_token_type,
            authorization_details=authorization_details,
            audience=audience,
            username=username,
        )

        token_request.additional_properties = d
        return token_request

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
