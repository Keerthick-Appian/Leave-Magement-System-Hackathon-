from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.process_model_variable import ProcessModelVariable


T = TypeVar("T", bound="ProcessModel")


@_attrs_define
class ProcessModel:
    """A process model design object. Use `?expand=variables` to include input/output
    variable definitions. Process model nodes and connections are not included.

        Attributes:
            appian_id (str): Appian-specific identifier for the process model
            name (str):
            description (None | str | Unset):
            version_identifier (None | str | Unset):
            variables (list[ProcessModelVariable] | None | Unset): Process variables. Only populated when ?expand=variables
                is specified.
    """

    appian_id: str
    name: str
    description: None | str | Unset = UNSET
    version_identifier: None | str | Unset = UNSET
    variables: list[ProcessModelVariable] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        appian_id = self.appian_id

        name = self.name

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        version_identifier: None | str | Unset
        if isinstance(self.version_identifier, Unset):
            version_identifier = UNSET
        else:
            version_identifier = self.version_identifier

        variables: list[dict[str, Any]] | None | Unset
        if isinstance(self.variables, Unset):
            variables = UNSET
        elif isinstance(self.variables, list):
            variables = []
            for variables_type_0_item_data in self.variables:
                variables_type_0_item = variables_type_0_item_data.to_dict()
                variables.append(variables_type_0_item)

        else:
            variables = self.variables

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "appianId": appian_id,
                "name": name,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if version_identifier is not UNSET:
            field_dict["versionIdentifier"] = version_identifier
        if variables is not UNSET:
            field_dict["variables"] = variables

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.process_model_variable import ProcessModelVariable  # noqa: PLC0415

        d = dict(src_dict)
        appian_id = d.pop("appianId")

        name = d.pop("name")

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        def _parse_version_identifier(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        version_identifier = _parse_version_identifier(d.pop("versionIdentifier", UNSET))

        def _parse_variables(data: object) -> list[ProcessModelVariable] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                variables_type_0 = []
                _variables_type_0 = data
                for variables_type_0_item_data in _variables_type_0:
                    variables_type_0_item = ProcessModelVariable.from_dict(variables_type_0_item_data)

                    variables_type_0.append(variables_type_0_item)

                return variables_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ProcessModelVariable] | None | Unset, data)

        variables = _parse_variables(d.pop("variables", UNSET))

        process_model = cls(
            appian_id=appian_id,
            name=name,
            description=description,
            version_identifier=version_identifier,
            variables=variables,
        )

        process_model.additional_properties = d
        return process_model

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
