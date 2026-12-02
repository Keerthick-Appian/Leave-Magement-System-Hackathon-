from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdateInterfaceExpressionRequest")


@_attrs_define
class UpdateInterfaceExpressionRequest:
    """Request body for replacing an interface's SAIL expression. Only the expression is modified; name, description and
    inputs are left unchanged.

        Attributes:
            expression (None | str): The SAIL expression that renders this interface. Send null or an empty string to clear
                it. Not validated when the request sets `validate=false`.
                 Example: a!formLayout(
                  label: "Customer Information",
                  contents: {
                    a!textField(
                      label: "Name",
                      value: ri!customerName,
                      saveInto: ri!customerName
                    )
                  }
                )
                .
            version_id (str | Unset): Version ID for optimistic concurrency control. If provided, validates against current
                version.
    """

    expression: None | str
    version_id: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        expression: None | str
        expression = self.expression

        version_id = self.version_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "expression": expression,
            }
        )
        if version_id is not UNSET:
            field_dict["versionId"] = version_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_expression(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        expression = _parse_expression(d.pop("expression"))

        version_id = d.pop("versionId", UNSET)

        update_interface_expression_request = cls(
            expression=expression,
            version_id=version_id,
        )

        return update_interface_expression_request
