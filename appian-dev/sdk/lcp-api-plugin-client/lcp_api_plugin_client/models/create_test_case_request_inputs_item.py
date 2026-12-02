from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateTestCaseRequestInputsItem")


@_attrs_define
class CreateTestCaseRequestInputsItem:
    """
    Attributes:
        name (str): Input parameter name
        value (str): SAIL expression string for the input value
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

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        value = self.value

        type_: None | str | Unset
        if isinstance(self.type_, Unset):
            type_ = UNSET
        else:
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

        def _parse_type_(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        type_ = _parse_type_(d.pop("type", UNSET))

        create_test_case_request_inputs_item = cls(
            name=name,
            value=value,
            type_=type_,
        )

        return create_test_case_request_inputs_item
