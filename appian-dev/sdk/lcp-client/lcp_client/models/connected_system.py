from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.connected_system_capabilities_type_0 import ConnectedSystemCapabilitiesType0
    from ..models.connected_system_configurations_type_0 import ConnectedSystemConfigurationsType0


T = TypeVar("T", bound="ConnectedSystem")


@_attrs_define
class ConnectedSystem:
    """A connected system represents a configured connection to an external service.
    The `type` field indicates what kind of external service this connects to.
    Use `?expand=capabilities` to discover what actions are available.

        Attributes:
            uuid (str): Server-generated unique identifier for this connected system
            name (str):
            type_ (str): The connected system type. Known values: mcp, http, openapi, database. Used as the filter value in
                GET /connected-systems?type={type}.
            description (None | str | Unset):
            logo_id (int | None | Unset):
            capabilities (ConnectedSystemCapabilitiesType0 | None | Unset): Available capabilities for this connected
                system. Only included when expand=capabilities is specified on the request.
            configurations (ConnectedSystemConfigurationsType0 | None | Unset): Configurations for this connected system,
                including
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

                  Note: OAuth 2.0 Authorization Code Grant is not yet supported via API and will return a 501 Not Implemented
                error.

                API Key additionally includes:
                  - apiKey: The API key value
                  - headerName: Header name (e.g., "X-Api-Key")
                  - headerPrefix: Optional prefix (e.g., "Bearer")
                 Example: {'authType': 'OAuth 2.0: Client Credentials Grant', 'serverUrl': 'https://mcp-server.example.com',
                'authToken': 'eyJhbGciOiJSUzI1NiIs...', 'clientId': 'my-client-id', 'tokenUrl':
                'https://auth.example.com/oauth/token'}.
    """

    uuid: str
    name: str
    type_: str
    description: None | str | Unset = UNSET
    logo_id: int | None | Unset = UNSET
    capabilities: ConnectedSystemCapabilitiesType0 | None | Unset = UNSET
    configurations: ConnectedSystemConfigurationsType0 | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.connected_system_capabilities_type_0 import ConnectedSystemCapabilitiesType0  # noqa: PLC0415
        from ..models.connected_system_configurations_type_0 import ConnectedSystemConfigurationsType0  # noqa: PLC0415

        uuid = self.uuid

        name = self.name

        type_ = self.type_

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        logo_id: int | None | Unset
        if isinstance(self.logo_id, Unset):
            logo_id = UNSET
        else:
            logo_id = self.logo_id

        capabilities: dict[str, Any] | None | Unset
        if isinstance(self.capabilities, Unset):
            capabilities = UNSET
        elif isinstance(self.capabilities, ConnectedSystemCapabilitiesType0):
            capabilities = self.capabilities.to_dict()
        else:
            capabilities = self.capabilities

        configurations: dict[str, Any] | None | Unset
        if isinstance(self.configurations, Unset):
            configurations = UNSET
        elif isinstance(self.configurations, ConnectedSystemConfigurationsType0):
            configurations = self.configurations.to_dict()
        else:
            configurations = self.configurations

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "uuid": uuid,
                "name": name,
                "type": type_,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if logo_id is not UNSET:
            field_dict["logoId"] = logo_id
        if capabilities is not UNSET:
            field_dict["capabilities"] = capabilities
        if configurations is not UNSET:
            field_dict["configurations"] = configurations

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.connected_system_capabilities_type_0 import ConnectedSystemCapabilitiesType0  # noqa: PLC0415
        from ..models.connected_system_configurations_type_0 import ConnectedSystemConfigurationsType0  # noqa: PLC0415

        d = dict(src_dict)
        uuid = d.pop("uuid")

        name = d.pop("name")

        type_ = d.pop("type")

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        def _parse_logo_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        logo_id = _parse_logo_id(d.pop("logoId", UNSET))

        def _parse_capabilities(data: object) -> ConnectedSystemCapabilitiesType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                capabilities_type_0 = ConnectedSystemCapabilitiesType0.from_dict(data)

                return capabilities_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ConnectedSystemCapabilitiesType0 | None | Unset, data)

        capabilities = _parse_capabilities(d.pop("capabilities", UNSET))

        def _parse_configurations(data: object) -> ConnectedSystemConfigurationsType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                configurations_type_0 = ConnectedSystemConfigurationsType0.from_dict(data)

                return configurations_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ConnectedSystemConfigurationsType0 | None | Unset, data)

        configurations = _parse_configurations(d.pop("configurations", UNSET))

        connected_system = cls(
            uuid=uuid,
            name=name,
            type_=type_,
            description=description,
            logo_id=logo_id,
            capabilities=capabilities,
            configurations=configurations,
        )

        connected_system.additional_properties = d
        return connected_system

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
