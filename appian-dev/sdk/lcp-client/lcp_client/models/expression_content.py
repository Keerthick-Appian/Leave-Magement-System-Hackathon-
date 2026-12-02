from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="ExpressionContent")


@_attrs_define
class ExpressionContent:
    """
    Attributes:
        expression (None | str): The expression content. Send null or empty string to clear the expression.
    """

    expression: None | str

    def to_dict(self) -> dict[str, Any]:
        expression: None | str
        expression = self.expression

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "expression": expression,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_expression(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        expression = _parse_expression(d.pop("expression"))

        expression_content = cls(
            expression=expression,
        )

        return expression_content
