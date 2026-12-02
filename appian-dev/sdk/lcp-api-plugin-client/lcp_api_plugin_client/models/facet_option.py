from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.facet_option_operator import FacetOptionOperator
from ..types import UNSET, Unset

T = TypeVar("T", bound="FacetOption")


@_attrs_define
class FacetOption:
    """
    Attributes:
        label_expression (str | Unset): Display label for this bucket.
        operator (FacetOptionOperator | Unset): EQUALS: field value equals the expression (mapped from
            FacetOperator.IN). NOT_EQUALS: field value does not equal the expression (mapped from FacetOperator.NOT_IN).
            BETWEEN: field value is between lower and upper limits.
        value (str | Unset): Expression for the filter value. Used by EQUALS and NOT_EQUALS operators.
        lower_limit_expression (str | Unset): Lower bound expression for BETWEEN operator.
        upper_limit_expression (str | Unset): Upper bound expression for BETWEEN operator.
    """

    label_expression: str | Unset = UNSET
    operator: FacetOptionOperator | Unset = UNSET
    value: str | Unset = UNSET
    lower_limit_expression: str | Unset = UNSET
    upper_limit_expression: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        label_expression = self.label_expression

        operator: str | Unset = UNSET
        if not isinstance(self.operator, Unset):
            operator = self.operator.value

        value = self.value

        lower_limit_expression = self.lower_limit_expression

        upper_limit_expression = self.upper_limit_expression

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if label_expression is not UNSET:
            field_dict["labelExpression"] = label_expression
        if operator is not UNSET:
            field_dict["operator"] = operator
        if value is not UNSET:
            field_dict["value"] = value
        if lower_limit_expression is not UNSET:
            field_dict["lowerLimitExpression"] = lower_limit_expression
        if upper_limit_expression is not UNSET:
            field_dict["upperLimitExpression"] = upper_limit_expression

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        label_expression = d.pop("labelExpression", UNSET)

        _operator = d.pop("operator", UNSET)
        operator: FacetOptionOperator | Unset
        if isinstance(_operator, Unset):
            operator = UNSET
        else:
            operator = FacetOptionOperator(_operator)

        value = d.pop("value", UNSET)

        lower_limit_expression = d.pop("lowerLimitExpression", UNSET)

        upper_limit_expression = d.pop("upperLimitExpression", UNSET)

        facet_option = cls(
            label_expression=label_expression,
            operator=operator,
            value=value,
            lower_limit_expression=lower_limit_expression,
            upper_limit_expression=upper_limit_expression,
        )

        return facet_option
