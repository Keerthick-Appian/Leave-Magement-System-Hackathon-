from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.environment_limit_list import EnvironmentLimitList


T = TypeVar("T", bound="EnvironmentSettings")


@_attrs_define
class EnvironmentSettings:
    """How this environment identifies itself and the limits it runs under.

    The identity fields answer "which site am I pointed at, and may I write to it" from the site itself rather than from
    whatever host name the caller happened to use. `production` is always present, both `true` and `false`: a client
    that cannot tell a production site from a development one has to assume the worse of the two, and an absent flag
    reads as neither.

    No credentials, no filesystem paths and no database settings — this response is written to a file on a developer's
    machine, the same reason a data source comes back without its connection URL.

        Attributes:
            appian_version (str): The Appian version this site runs. Example: 25.4.0.0.
            production (bool): Whether Appian considers this a production environment. Example: False.
            scheme (str | Unset):  Example: https.
            server_and_port (str | Unset): The host (and port, where non-default) Appian believes it is served at, which is
                not necessarily the one the caller reached it through. Example: example.appiancloud.com.
            context_path (str | Unset):  Example: /suite.
            limits (EnvironmentLimitList | Unset): The configured limits a design-time check has to know to say anything
                true about a process model — chaining depth, node-instance counts, subprocess nesting, rule depth. A list rather
                than a named field per limit, so a limit added later is a new row and not a schema change; clients key on
                `items[].name`.
    """

    appian_version: str
    production: bool
    scheme: str | Unset = UNSET
    server_and_port: str | Unset = UNSET
    context_path: str | Unset = UNSET
    limits: EnvironmentLimitList | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        appian_version = self.appian_version

        production = self.production

        scheme = self.scheme

        server_and_port = self.server_and_port

        context_path = self.context_path

        limits: dict[str, Any] | Unset = UNSET
        if not isinstance(self.limits, Unset):
            limits = self.limits.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "appianVersion": appian_version,
                "production": production,
            }
        )
        if scheme is not UNSET:
            field_dict["scheme"] = scheme
        if server_and_port is not UNSET:
            field_dict["serverAndPort"] = server_and_port
        if context_path is not UNSET:
            field_dict["contextPath"] = context_path
        if limits is not UNSET:
            field_dict["limits"] = limits

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.environment_limit_list import EnvironmentLimitList  # noqa: PLC0415

        d = dict(src_dict)
        appian_version = d.pop("appianVersion")

        production = d.pop("production")

        scheme = d.pop("scheme", UNSET)

        server_and_port = d.pop("serverAndPort", UNSET)

        context_path = d.pop("contextPath", UNSET)

        _limits = d.pop("limits", UNSET)
        limits: EnvironmentLimitList | Unset
        if isinstance(_limits, Unset):
            limits = UNSET
        else:
            limits = EnvironmentLimitList.from_dict(_limits)

        environment_settings = cls(
            appian_version=appian_version,
            production=production,
            scheme=scheme,
            server_and_port=server_and_port,
            context_path=context_path,
            limits=limits,
        )

        environment_settings.additional_properties = d
        return environment_settings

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
