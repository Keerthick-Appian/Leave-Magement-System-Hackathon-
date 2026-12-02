from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="EnvironmentSystemRule")


@_attrs_define
class EnvironmentSystemRule:
    """One system rule. Thinner than a palette entry deliberately: a rule declares no output type and no category, and its
    inputs are all optional as far as a caller is concerned, so `parameterNames` is the whole of the signature there is
    to report.

        Attributes:
            name (str): The rule name without its domain. An evolved rule is reported under its current display name, which
                is the name a caller should write.
                 Example: localVariables.
            full_name (str): Domain-qualified name — always the `a!` domain. The identity of the entry. Example:
                a!localVariables.
            uuid (str): The rule's uuid, which for a system rule is `SYSTEM_SYSRULES_` and its name. Example:
                SYSTEM_SYSRULES_localVariables.
            visible (bool): Whether *this* environment's feature toggles let the editor offer it. The analogue of a
                function's `toggledOff`, and reported rather than applied for the same reason: a rule under the engineering or
                home folder is withheld unless the matching toggle is on, and whether a call to it is an error depends on what
                the caller is checking.
                 Example: True.
            previously_evolved (bool): A superseded version of an evolved rule. Suggesting it would be advising a downgrade,
                which is why this is a flag and not a filter.
                 Example: False.
            parameter_names (list[str] | Unset): The rule's inputs in order. These are the keywords a keyword call may use.
                Absent when the rule takes none.
                 Example: ['text', 'size'].
    """

    name: str
    full_name: str
    uuid: str
    visible: bool
    previously_evolved: bool
    parameter_names: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        full_name = self.full_name

        uuid = self.uuid

        visible = self.visible

        previously_evolved = self.previously_evolved

        parameter_names: list[str] | Unset = UNSET
        if not isinstance(self.parameter_names, Unset):
            parameter_names = self.parameter_names

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "fullName": full_name,
                "uuid": uuid,
                "visible": visible,
                "previouslyEvolved": previously_evolved,
            }
        )
        if parameter_names is not UNSET:
            field_dict["parameterNames"] = parameter_names

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        full_name = d.pop("fullName")

        uuid = d.pop("uuid")

        visible = d.pop("visible")

        previously_evolved = d.pop("previouslyEvolved")

        parameter_names = cast(list[str], d.pop("parameterNames", UNSET))

        environment_system_rule = cls(
            name=name,
            full_name=full_name,
            uuid=uuid,
            visible=visible,
            previously_evolved=previously_evolved,
            parameter_names=parameter_names,
        )

        environment_system_rule.additional_properties = d
        return environment_system_rule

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
