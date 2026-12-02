from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="ValidateExpressionBinding")


@_attrs_define
class ValidateExpressionBinding:
    """A single variable binding available to a validated SAIL expression: the variable name plus its domain and Appian
    type so the expression can reference it.

        Attributes:
            name (str | Unset): Variable name (without the domain prefix)
            domain (str | Unset): Variable domain, e.g. 'ri' or 'ac'
            type_ (str | Unset): Appian type name of the variable
    """

    name: str | Unset = UNSET
    domain: str | Unset = UNSET
    type_: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        domain = self.domain

        type_ = self.type_

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if domain is not UNSET:
            field_dict["domain"] = domain
        if type_ is not UNSET:
            field_dict["type"] = type_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name", UNSET)

        domain = d.pop("domain", UNSET)

        type_ = d.pop("type", UNSET)

        validate_expression_binding = cls(
            name=name,
            domain=domain,
            type_=type_,
        )

        return validate_expression_binding
