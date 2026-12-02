from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.environment_data_source_list import EnvironmentDataSourceList
    from ..models.environment_function_list import EnvironmentFunctionList
    from ..models.environment_internal_function_list import EnvironmentInternalFunctionList
    from ..models.environment_internal_system_rule_list import EnvironmentInternalSystemRuleList
    from ..models.environment_plugin_list import EnvironmentPluginList
    from ..models.environment_settings import EnvironmentSettings
    from ..models.environment_system_rule_list import EnvironmentSystemRuleList


T = TypeVar("T", bound="Environment")


@_attrs_define
class Environment:
    """What this Appian environment offers, as opposed to what any one application contains. Every section is optional: one
    omitted was either not requested or named in `errors`.

        Attributes:
            functions (EnvironmentFunctionList | Unset): The expression function palette — the set the expression editor
                would offer, which is the set an expression may use. Withholding reasons are reported per entry, not applied.
            internal_functions (EnvironmentInternalFunctionList | Unset): Domain-qualified names the evaluator holds that
                the palette does not. A name here exists but is not a supported function — neither "no such function" nor
                "fine".
            system_rules (EnvironmentSystemRuleList | Unset): The system rules under Appian's visible root — the Appian-
                authored rules the `a!` domain resolves and the expression editor offers. Visible system rules are also merged
                into `functions` under the `a` domain, so the two lists overlap; this one is the tree, and the palette is what
                this environment's toggles left of it.
            internal_system_rules (EnvironmentInternalSystemRuleList | Unset): Domain-qualified names of the system rules
                under Appian's hidden root, less anything also reachable from the visible one. A name here resolves but is not a
                supported rule — deprecated rules live here, so this is the list that tells a call to something Appian has
                withdrawn from a call to something that never existed.
            plugins (EnvironmentPluginList | Unset): Every enabled plugin and the modules it contributes.
            data_sources (EnvironmentDataSourceList | Unset): The environment's data sources, by name. Credentials are never
                included — see `EnvironmentDataSource`.
            settings (EnvironmentSettings | Unset): How this environment identifies itself and the limits it runs under.

                The identity fields answer "which site am I pointed at, and may I write to it" from the site itself rather than
                from whatever host name the caller happened to use. `production` is always present, both `true` and `false`: a
                client that cannot tell a production site from a development one has to assume the worse of the two, and an
                absent flag reads as neither.

                No credentials, no filesystem paths and no database settings — this response is written to a file on a
                developer's machine, the same reason a data source comes back without its connection URL.
            errors (list[str] | Unset): One entry per section that could not be read, prefixed with the section name.
                Present only when a section failed; the sections that succeeded are still here.
                 Example: ['dataSources: no bean of type DataSourceService'].
    """

    functions: EnvironmentFunctionList | Unset = UNSET
    internal_functions: EnvironmentInternalFunctionList | Unset = UNSET
    system_rules: EnvironmentSystemRuleList | Unset = UNSET
    internal_system_rules: EnvironmentInternalSystemRuleList | Unset = UNSET
    plugins: EnvironmentPluginList | Unset = UNSET
    data_sources: EnvironmentDataSourceList | Unset = UNSET
    settings: EnvironmentSettings | Unset = UNSET
    errors: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        functions: dict[str, Any] | Unset = UNSET
        if not isinstance(self.functions, Unset):
            functions = self.functions.to_dict()

        internal_functions: dict[str, Any] | Unset = UNSET
        if not isinstance(self.internal_functions, Unset):
            internal_functions = self.internal_functions.to_dict()

        system_rules: dict[str, Any] | Unset = UNSET
        if not isinstance(self.system_rules, Unset):
            system_rules = self.system_rules.to_dict()

        internal_system_rules: dict[str, Any] | Unset = UNSET
        if not isinstance(self.internal_system_rules, Unset):
            internal_system_rules = self.internal_system_rules.to_dict()

        plugins: dict[str, Any] | Unset = UNSET
        if not isinstance(self.plugins, Unset):
            plugins = self.plugins.to_dict()

        data_sources: dict[str, Any] | Unset = UNSET
        if not isinstance(self.data_sources, Unset):
            data_sources = self.data_sources.to_dict()

        settings: dict[str, Any] | Unset = UNSET
        if not isinstance(self.settings, Unset):
            settings = self.settings.to_dict()

        errors: list[str] | Unset = UNSET
        if not isinstance(self.errors, Unset):
            errors = self.errors

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if functions is not UNSET:
            field_dict["functions"] = functions
        if internal_functions is not UNSET:
            field_dict["internalFunctions"] = internal_functions
        if system_rules is not UNSET:
            field_dict["systemRules"] = system_rules
        if internal_system_rules is not UNSET:
            field_dict["internalSystemRules"] = internal_system_rules
        if plugins is not UNSET:
            field_dict["plugins"] = plugins
        if data_sources is not UNSET:
            field_dict["dataSources"] = data_sources
        if settings is not UNSET:
            field_dict["settings"] = settings
        if errors is not UNSET:
            field_dict["errors"] = errors

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.environment_data_source_list import EnvironmentDataSourceList  # noqa: PLC0415
        from ..models.environment_function_list import EnvironmentFunctionList  # noqa: PLC0415
        from ..models.environment_internal_function_list import EnvironmentInternalFunctionList  # noqa: PLC0415
        from ..models.environment_internal_system_rule_list import EnvironmentInternalSystemRuleList  # noqa: PLC0415
        from ..models.environment_plugin_list import EnvironmentPluginList  # noqa: PLC0415
        from ..models.environment_settings import EnvironmentSettings  # noqa: PLC0415
        from ..models.environment_system_rule_list import EnvironmentSystemRuleList  # noqa: PLC0415

        d = dict(src_dict)
        _functions = d.pop("functions", UNSET)
        functions: EnvironmentFunctionList | Unset
        if isinstance(_functions, Unset):
            functions = UNSET
        else:
            functions = EnvironmentFunctionList.from_dict(_functions)

        _internal_functions = d.pop("internalFunctions", UNSET)
        internal_functions: EnvironmentInternalFunctionList | Unset
        if isinstance(_internal_functions, Unset):
            internal_functions = UNSET
        else:
            internal_functions = EnvironmentInternalFunctionList.from_dict(_internal_functions)

        _system_rules = d.pop("systemRules", UNSET)
        system_rules: EnvironmentSystemRuleList | Unset
        if isinstance(_system_rules, Unset):
            system_rules = UNSET
        else:
            system_rules = EnvironmentSystemRuleList.from_dict(_system_rules)

        _internal_system_rules = d.pop("internalSystemRules", UNSET)
        internal_system_rules: EnvironmentInternalSystemRuleList | Unset
        if isinstance(_internal_system_rules, Unset):
            internal_system_rules = UNSET
        else:
            internal_system_rules = EnvironmentInternalSystemRuleList.from_dict(_internal_system_rules)

        _plugins = d.pop("plugins", UNSET)
        plugins: EnvironmentPluginList | Unset
        if isinstance(_plugins, Unset):
            plugins = UNSET
        else:
            plugins = EnvironmentPluginList.from_dict(_plugins)

        _data_sources = d.pop("dataSources", UNSET)
        data_sources: EnvironmentDataSourceList | Unset
        if isinstance(_data_sources, Unset):
            data_sources = UNSET
        else:
            data_sources = EnvironmentDataSourceList.from_dict(_data_sources)

        _settings = d.pop("settings", UNSET)
        settings: EnvironmentSettings | Unset
        if isinstance(_settings, Unset):
            settings = UNSET
        else:
            settings = EnvironmentSettings.from_dict(_settings)

        errors = cast(list[str], d.pop("errors", UNSET))

        environment = cls(
            functions=functions,
            internal_functions=internal_functions,
            system_rules=system_rules,
            internal_system_rules=internal_system_rules,
            plugins=plugins,
            data_sources=data_sources,
            settings=settings,
            errors=errors,
        )

        environment.additional_properties = d
        return environment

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
