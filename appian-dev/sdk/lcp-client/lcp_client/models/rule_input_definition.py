from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="RuleInputDefinition")


@_attrs_define
class RuleInputDefinition:
    """Standard rule input definition used across design objects.
    Defines an input parameter with name, type, and optional description.

        Attributes:
            name (str): Parameter name
            type_ (str): Type QName in the format {namespace}localName.
                Append ?list for list types.
                Examples:
                - {http://www.appian.com/ae/types/2009}Text
                - {http://www.appian.com/ae/types/2009}Integer
                - {http://www.appian.com/ae/types/2009}Boolean?list
            description (None | str | Unset): Optional parameter description
    """

    name: str
    type_: str
    description: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        type_ = self.type_

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
                "type": type_,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        type_ = d.pop("type")

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        rule_input_definition = cls(
            name=name,
            type_=type_,
            description=description,
        )

        return rule_input_definition
