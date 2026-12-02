from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.environment_function_parameter import EnvironmentFunctionParameter


T = TypeVar("T", bound="EnvironmentFunction")


@_attrs_define
class EnvironmentFunction:
    """One palette entry. `name` is unqualified and `fullName` carries the domain; the same name can exist in more than one
    domain, so `fullName` is the identity.

        Attributes:
            name (str): The function name without its domain, spelled as the editor spells it. Example: queryFilter.
            full_name (str): Domain-qualified name. The identity of the entry. Example: a!queryFilter.
            domain (str): The function's domain. Not a supportedness signal: documented functions live in both `fn` and `a`,
                and so do undocumented internal ones.
                 Example: a.
            category (str): The palette category the function is listed under. Stable across calls — where a category merge
                lists a function twice, the first is reported.
                 Example: Query.
            hidden_from_autosuggest (bool): The function is explicitly withheld from the editor's completions. It is still
                callable; this is a visibility decision, not a restriction.
                 Example: False.
            hidden_from_documentation (bool): Withheld from generated documentation. Independent of the flag above. Example:
                False.
            previously_evolved (bool): A superseded version of an evolved function. Suggesting it would be advising a
                downgrade, which is why this is a flag and not a filter.
                 Example: False.
            toggled_off (bool): Withheld by *this* environment's feature toggles, so it is not callable here even though the
                palette lists it. The one field whose value another environment running the same Appian version may legitimately
                disagree with.
                 Example: False.
            output_type (str | Unset): The declared return type id, when the function declares one. Example: 9.
            output_type_name (str | Unset): The declared return type's system name, when it has one. Example: Boolean.
            parameters (list[EnvironmentFunctionParameter] | Unset): The function's declared parameters in order. Their
                names are the keywords a keyword call may use, and their count is the arity a positional call must match.
            description (str | Unset): The designer's help text for the function, when it declares one. Example: Creates a
                filter to apply to a query..
            unlimited_parameters (bool | Unset): Present and `true` when the function takes any number of arguments, in
                which case `parameters` bounds nothing.
                 Example: False.
    """

    name: str
    full_name: str
    domain: str
    category: str
    hidden_from_autosuggest: bool
    hidden_from_documentation: bool
    previously_evolved: bool
    toggled_off: bool
    output_type: str | Unset = UNSET
    output_type_name: str | Unset = UNSET
    parameters: list[EnvironmentFunctionParameter] | Unset = UNSET
    description: str | Unset = UNSET
    unlimited_parameters: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        full_name = self.full_name

        domain = self.domain

        category = self.category

        hidden_from_autosuggest = self.hidden_from_autosuggest

        hidden_from_documentation = self.hidden_from_documentation

        previously_evolved = self.previously_evolved

        toggled_off = self.toggled_off

        output_type = self.output_type

        output_type_name = self.output_type_name

        parameters: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.parameters, Unset):
            parameters = []
            for parameters_item_data in self.parameters:
                parameters_item = parameters_item_data.to_dict()
                parameters.append(parameters_item)

        description = self.description

        unlimited_parameters = self.unlimited_parameters

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "fullName": full_name,
                "domain": domain,
                "category": category,
                "hiddenFromAutosuggest": hidden_from_autosuggest,
                "hiddenFromDocumentation": hidden_from_documentation,
                "previouslyEvolved": previously_evolved,
                "toggledOff": toggled_off,
            }
        )
        if output_type is not UNSET:
            field_dict["outputType"] = output_type
        if output_type_name is not UNSET:
            field_dict["outputTypeName"] = output_type_name
        if parameters is not UNSET:
            field_dict["parameters"] = parameters
        if description is not UNSET:
            field_dict["description"] = description
        if unlimited_parameters is not UNSET:
            field_dict["unlimitedParameters"] = unlimited_parameters

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.environment_function_parameter import EnvironmentFunctionParameter  # noqa: PLC0415

        d = dict(src_dict)
        name = d.pop("name")

        full_name = d.pop("fullName")

        domain = d.pop("domain")

        category = d.pop("category")

        hidden_from_autosuggest = d.pop("hiddenFromAutosuggest")

        hidden_from_documentation = d.pop("hiddenFromDocumentation")

        previously_evolved = d.pop("previouslyEvolved")

        toggled_off = d.pop("toggledOff")

        output_type = d.pop("outputType", UNSET)

        output_type_name = d.pop("outputTypeName", UNSET)

        _parameters = d.pop("parameters", UNSET)
        parameters: list[EnvironmentFunctionParameter] | Unset = UNSET
        if _parameters is not UNSET:
            parameters = []
            for parameters_item_data in _parameters:
                parameters_item = EnvironmentFunctionParameter.from_dict(parameters_item_data)

                parameters.append(parameters_item)

        description = d.pop("description", UNSET)

        unlimited_parameters = d.pop("unlimitedParameters", UNSET)

        environment_function = cls(
            name=name,
            full_name=full_name,
            domain=domain,
            category=category,
            hidden_from_autosuggest=hidden_from_autosuggest,
            hidden_from_documentation=hidden_from_documentation,
            previously_evolved=previously_evolved,
            toggled_off=toggled_off,
            output_type=output_type,
            output_type_name=output_type_name,
            parameters=parameters,
            description=description,
            unlimited_parameters=unlimited_parameters,
        )

        environment_function.additional_properties = d
        return environment_function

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
