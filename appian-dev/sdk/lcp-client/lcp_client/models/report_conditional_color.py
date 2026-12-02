from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.report_conditional_color_color import ReportConditionalColorColor
from ..models.report_conditional_color_operator import ReportConditionalColorOperator
from ..types import UNSET, Unset

T = TypeVar("T", bound="ReportConditionalColor")


@_attrs_define
class ReportConditionalColor:
    """
    Attributes:
        color (ReportConditionalColorColor | Unset):
        operator (ReportConditionalColorOperator | Unset):
        value (float | Unset):
    """

    color: ReportConditionalColorColor | Unset = UNSET
    operator: ReportConditionalColorOperator | Unset = UNSET
    value: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        color: str | Unset = UNSET
        if not isinstance(self.color, Unset):
            color = self.color.value

        operator: str | Unset = UNSET
        if not isinstance(self.operator, Unset):
            operator = self.operator.value

        value = self.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if color is not UNSET:
            field_dict["color"] = color
        if operator is not UNSET:
            field_dict["operator"] = operator
        if value is not UNSET:
            field_dict["value"] = value

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _color = d.pop("color", UNSET)
        color: ReportConditionalColorColor | Unset
        if isinstance(_color, Unset):
            color = UNSET
        else:
            color = ReportConditionalColorColor(_color)

        _operator = d.pop("operator", UNSET)
        operator: ReportConditionalColorOperator | Unset
        if isinstance(_operator, Unset):
            operator = UNSET
        else:
            operator = ReportConditionalColorOperator(_operator)

        value = d.pop("value", UNSET)

        report_conditional_color = cls(
            color=color,
            operator=operator,
            value=value,
        )

        report_conditional_color.additional_properties = d
        return report_conditional_color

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
