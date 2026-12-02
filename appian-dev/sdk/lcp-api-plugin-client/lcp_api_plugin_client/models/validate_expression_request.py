from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.validate_expression_binding import ValidateExpressionBinding


T = TypeVar("T", bound="ValidateExpressionRequest")


@_attrs_define
class ValidateExpressionRequest:
    """
    Attributes:
        expression (str): SAIL expression to validate
        bindings (list[ValidateExpressionBinding] | Unset): Optional variable bindings available to the expression. Each
            binding names a variable and its Appian type so the expression can reference it.
        is_interface (bool | Unset): Set true when validating an interface/form expression (a SAIL component tree),
            which routes through the strict interface eval path that supplies client-state context. Leave false/omitted for
            ordinary expressions.
    """

    expression: str
    bindings: list[ValidateExpressionBinding] | Unset = UNSET
    is_interface: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        expression = self.expression

        bindings: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.bindings, Unset):
            bindings = []
            for bindings_item_data in self.bindings:
                bindings_item = bindings_item_data.to_dict()
                bindings.append(bindings_item)

        is_interface = self.is_interface

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "expression": expression,
            }
        )
        if bindings is not UNSET:
            field_dict["bindings"] = bindings
        if is_interface is not UNSET:
            field_dict["isInterface"] = is_interface

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.validate_expression_binding import ValidateExpressionBinding  # noqa: PLC0415

        d = dict(src_dict)
        expression = d.pop("expression")

        _bindings = d.pop("bindings", UNSET)
        bindings: list[ValidateExpressionBinding] | Unset = UNSET
        if _bindings is not UNSET:
            bindings = []
            for bindings_item_data in _bindings:
                bindings_item = ValidateExpressionBinding.from_dict(bindings_item_data)

                bindings.append(bindings_item)

        is_interface = d.pop("isInterface", UNSET)

        validate_expression_request = cls(
            expression=expression,
            bindings=bindings,
            is_interface=is_interface,
        )

        return validate_expression_request
