from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="IntegrationTestInput")


@_attrs_define
class IntegrationTestInput:
    """A test input value for an integration, used during body validation and saved as the default test case.

    Attributes:
        name (str): Input parameter name (must match an input in the 'inputs' array) Example: requirements.
        value (str): SAIL expression representing the test value. It is evaluated, not treated as a literal, so text
            values need embedded quotes ('"abc"'). Example: "Build a customer dashboard".
        type_ (str | Unset): Appian type name (optional, inferred from inputs if not provided) Example: Text.
    """

    name: str
    value: str
    type_: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        value = self.value

        type_ = self.type_

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
                "value": value,
            }
        )
        if type_ is not UNSET:
            field_dict["type"] = type_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        value = d.pop("value")

        type_ = d.pop("type", UNSET)

        integration_test_input = cls(
            name=name,
            value=value,
            type_=type_,
        )

        return integration_test_input
