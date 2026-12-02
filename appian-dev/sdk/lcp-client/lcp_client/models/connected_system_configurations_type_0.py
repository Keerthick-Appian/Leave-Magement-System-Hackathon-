from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="ConnectedSystemConfigurationsType0")


@_attrs_define
class ConnectedSystemConfigurationsType0:
    """Configurations for this connected system, including
    secured values such as credentials and server URIs. Only included
    when expand=configurations is specified on the request. Currently
    only supported for MCP-type connected systems.

    All responses include:
      - authType: Authentication type (e.g., "OAuth 2.0: Client Credentials Grant", "API Key")
      - serverUrl: MCP server URL

    OAuth 2.0 Client Credentials additionally includes:
      - authToken: Current OAuth access token
      - clientId: OAuth client ID
      - clientSecret: OAuth client secret
      - tokenUrl: Token endpoint URL
      - scope: OAuth scopes

    OAuth 2.0 Authorization Code additionally includes:
      - authToken: Current OAuth access token
      - clientId: OAuth client ID
      - clientSecret: OAuth client secret
      - tokenUrl: Token endpoint URL
      - scope: OAuth scopes
      - authUrl: Authorization endpoint URL

      Note: OAuth 2.0 Authorization Code Grant is not yet supported via API and will return a 501 Not Implemented error.

    API Key additionally includes:
      - apiKey: The API key value
      - headerName: Header name (e.g., "X-Api-Key")
      - headerPrefix: Optional prefix (e.g., "Bearer")

        Example:
            {'authType': 'OAuth 2.0: Client Credentials Grant', 'serverUrl': 'https://mcp-server.example.com', 'authToken':
                'eyJhbGciOiJSUzI1NiIs...', 'clientId': 'my-client-id', 'tokenUrl': 'https://auth.example.com/oauth/token'}

    """

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        connected_system_configurations_type_0 = cls()

        connected_system_configurations_type_0.additional_properties = d
        return connected_system_configurations_type_0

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
