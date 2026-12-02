from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="TestProcessModelRequestInputExpressionsType0")


@_attrs_define
class TestProcessModelRequestInputExpressionsType0:
    """Process parameters spelled as Appian expressions rather than as JSON values, keyed
    by parameter name. Use this for a value whose type JSON cannot carry.

    A JSON value carries no type, so the type has to arrive from somewhere else, and
    there are only three places it can come from: a top-level parameter takes it from
    its own declaration; a field inside a record row takes it from the record cast the
    endpoint wraps around the map; an entry inside a **Map** takes it from nobody, and
    is flattened. A Map parameter given `{"to": "a@b.c"}` reaches the process with that
    entry as Text (3), and no JSON spelling makes it an Email Address (34) — so send
    `{"inputExpressions": {"m": "a!map(to: toemailaddress(\\"a@b.c\\"))"}}` instead.

    Each expression is evaluated once, server-side, in the caller's own service
    context, and the result is bound to the parameter. A top-level parameter is still
    cast into its declared type by the parameter binder afterwards, so naming the type
    twice is harmless.

    Send each parameter in exactly one of `inputs` and `inputExpressions`. A parameter
    given in both, an entry that is not a non-empty string, or an `inputExpressions`
    that is not an object is refused with 400 naming the parameter — to send a null,
    use `inputs`, where a null arrives as the typed null of the declaration.

        Example:
            {'recipients': 'a!map(to: toemailaddress("a@b.c"), cc: toemailaddress("d@e.f"))', 'requestedOn': 'fn!date(2026,
                3, 20)'}

    """

    additional_properties: dict[str, str] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        test_process_model_request_input_expressions_type_0 = cls()

        test_process_model_request_input_expressions_type_0.additional_properties = d
        return test_process_model_request_input_expressions_type_0

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> str:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: str) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
