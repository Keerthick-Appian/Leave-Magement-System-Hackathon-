from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="TestCaseInputsItem")


@_attrs_define
class TestCaseInputsItem:
    """
    Attributes:
        name (str): Input parameter name
        value (str): An Appian SAIL expression. Validated on create/update via two-pass validation (parse + eval).
            Invalid expressions are rejected with HTTP 400.
        type_ (None | str | Unset): Read-only. The storage type Appian holds this input value under (e.g. "Number
            (Integer)", "Text"), or null when it is stored as an expression. A write CANNOT set it: both this route and the
            parent PUT construct every input as TypedValue(EXPRESSION, value) unconditionally, so a type sent here is
            discarded and the response reports null. Measured against plugin 26.6.85 — a POST sending an explicit type on
            every input stored none of them. This costs nothing behaviourally, because a typed input's `value` is already
            SAIL expression text that reconstructs the same value.
    """

    name: str
    value: str
    type_: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        value = self.value

        type_: None | str | Unset
        if isinstance(self.type_, Unset):
            type_ = UNSET
        else:
            type_ = self.type_

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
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

        def _parse_type_(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        type_ = _parse_type_(d.pop("type", UNSET))

        test_case_inputs_item = cls(
            name=name,
            value=value,
            type_=type_,
        )

        test_case_inputs_item.additional_properties = d
        return test_case_inputs_item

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
