from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="EnvironmentPlugin")


@_attrs_define
class EnvironmentPlugin:
    """One enabled plugin. `functions` holds callable lowercase spellings; every other module list holds display names, so
    none of them is the identifier the platform uses.

        Attributes:
            key (str):  Example: com.appiancorp.plugins.lcp.api.retrofit.
            name (str):  Example: Appian Dev MCP.
            version (str | Unset):  Example: 26.6.90.
            description (str | Unset):
            jar_file_name (str | Unset):  Example: devmcp-26.5-plus.jar.
            installed_on (datetime.datetime | Unset):  Example: 2026-09-05T18:04:11Z.
            functions (list[str] | Unset): Callable lowercase function names, as the plugin framework registers them. These
                are the names an expression writes; they are absent from `functions` above, because the palette and a plugin's
                contribution are separate lists.
                 Example: ['readdocumentcontent'].
            function_categories (list[str] | Unset): Display names of the palette categories the plugin contributes.
            smart_services (list[str] | Unset): **Display names**, not the type ids a process model names. `GET /process-
                models/node-types` answers that question.
                 Example: ['Create PDF from HTML'].
            servlets (list[str] | Unset): Display names of the servlets the plugin registers.
            datatypes (list[str] | Unset): The datatype names the plugin contributes — the `XmlType` name where every type
                in the module declares one, and otherwise the module's display name for all of them.
            components (list[str] | Unset): Display names of the component modules the plugin contributes.
            connected_systems (list[str] | Unset): Display names of the connected system templates the plugin contributes.
            driver_names (list[str] | Unset): JDBC driver class names the plugin loads. A driver whose class fails to load
                is omitted with a server-side warning, so this list can be shorter than the plugin's driver modules.
                 Example: ['com.mysql.cj.jdbc.Driver'].
    """

    key: str
    name: str
    version: str | Unset = UNSET
    description: str | Unset = UNSET
    jar_file_name: str | Unset = UNSET
    installed_on: datetime.datetime | Unset = UNSET
    functions: list[str] | Unset = UNSET
    function_categories: list[str] | Unset = UNSET
    smart_services: list[str] | Unset = UNSET
    servlets: list[str] | Unset = UNSET
    datatypes: list[str] | Unset = UNSET
    components: list[str] | Unset = UNSET
    connected_systems: list[str] | Unset = UNSET
    driver_names: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        key = self.key

        name = self.name

        version = self.version

        description = self.description

        jar_file_name = self.jar_file_name

        installed_on: str | Unset = UNSET
        if not isinstance(self.installed_on, Unset):
            installed_on = self.installed_on.isoformat()

        functions: list[str] | Unset = UNSET
        if not isinstance(self.functions, Unset):
            functions = self.functions

        function_categories: list[str] | Unset = UNSET
        if not isinstance(self.function_categories, Unset):
            function_categories = self.function_categories

        smart_services: list[str] | Unset = UNSET
        if not isinstance(self.smart_services, Unset):
            smart_services = self.smart_services

        servlets: list[str] | Unset = UNSET
        if not isinstance(self.servlets, Unset):
            servlets = self.servlets

        datatypes: list[str] | Unset = UNSET
        if not isinstance(self.datatypes, Unset):
            datatypes = self.datatypes

        components: list[str] | Unset = UNSET
        if not isinstance(self.components, Unset):
            components = self.components

        connected_systems: list[str] | Unset = UNSET
        if not isinstance(self.connected_systems, Unset):
            connected_systems = self.connected_systems

        driver_names: list[str] | Unset = UNSET
        if not isinstance(self.driver_names, Unset):
            driver_names = self.driver_names

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "key": key,
                "name": name,
            }
        )
        if version is not UNSET:
            field_dict["version"] = version
        if description is not UNSET:
            field_dict["description"] = description
        if jar_file_name is not UNSET:
            field_dict["jarFileName"] = jar_file_name
        if installed_on is not UNSET:
            field_dict["installedOn"] = installed_on
        if functions is not UNSET:
            field_dict["functions"] = functions
        if function_categories is not UNSET:
            field_dict["functionCategories"] = function_categories
        if smart_services is not UNSET:
            field_dict["smartServices"] = smart_services
        if servlets is not UNSET:
            field_dict["servlets"] = servlets
        if datatypes is not UNSET:
            field_dict["datatypes"] = datatypes
        if components is not UNSET:
            field_dict["components"] = components
        if connected_systems is not UNSET:
            field_dict["connectedSystems"] = connected_systems
        if driver_names is not UNSET:
            field_dict["driverNames"] = driver_names

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        key = d.pop("key")

        name = d.pop("name")

        version = d.pop("version", UNSET)

        description = d.pop("description", UNSET)

        jar_file_name = d.pop("jarFileName", UNSET)

        _installed_on = d.pop("installedOn", UNSET)
        installed_on: datetime.datetime | Unset
        if isinstance(_installed_on, Unset):
            installed_on = UNSET
        else:
            installed_on = datetime.datetime.fromisoformat(_installed_on)

        functions = cast(list[str], d.pop("functions", UNSET))

        function_categories = cast(list[str], d.pop("functionCategories", UNSET))

        smart_services = cast(list[str], d.pop("smartServices", UNSET))

        servlets = cast(list[str], d.pop("servlets", UNSET))

        datatypes = cast(list[str], d.pop("datatypes", UNSET))

        components = cast(list[str], d.pop("components", UNSET))

        connected_systems = cast(list[str], d.pop("connectedSystems", UNSET))

        driver_names = cast(list[str], d.pop("driverNames", UNSET))

        environment_plugin = cls(
            key=key,
            name=name,
            version=version,
            description=description,
            jar_file_name=jar_file_name,
            installed_on=installed_on,
            functions=functions,
            function_categories=function_categories,
            smart_services=smart_services,
            servlets=servlets,
            datatypes=datatypes,
            components=components,
            connected_systems=connected_systems,
            driver_names=driver_names,
        )

        environment_plugin.additional_properties = d
        return environment_plugin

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
