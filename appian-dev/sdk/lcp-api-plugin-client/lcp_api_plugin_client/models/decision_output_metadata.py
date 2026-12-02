from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="DecisionOutputMetadata")


@_attrs_define
class DecisionOutputMetadata:
    """The designer's metadata for one output column of a decision.

    Attributes:
        output_id (int | Unset): The id of the output this entry describes; the pairing key. Example: 1.
        name_ref (str | Unset): The column's name. Example: approver.
        allowed_labels_expr (str | Unset): An expression for the labels the designer offers for this column. Example:
            {"Manager","Director"}.
        allowed_values_expr (str | Unset): An expression for the values those labels stand for. Example:
            {"manager","director"}.
        type_name (str | Unset): The column's type, as a name the platform resolves. The only statement a column's type
            gets: the platform derives the numeric type id from this name on demand and stores only the name, so the name is
            the authority and no id is served. Example: Text.
    """

    output_id: int | Unset = UNSET
    name_ref: str | Unset = UNSET
    allowed_labels_expr: str | Unset = UNSET
    allowed_values_expr: str | Unset = UNSET
    type_name: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        output_id = self.output_id

        name_ref = self.name_ref

        allowed_labels_expr = self.allowed_labels_expr

        allowed_values_expr = self.allowed_values_expr

        type_name = self.type_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if output_id is not UNSET:
            field_dict["outputId"] = output_id
        if name_ref is not UNSET:
            field_dict["nameRef"] = name_ref
        if allowed_labels_expr is not UNSET:
            field_dict["allowedLabelsExpr"] = allowed_labels_expr
        if allowed_values_expr is not UNSET:
            field_dict["allowedValuesExpr"] = allowed_values_expr
        if type_name is not UNSET:
            field_dict["typeName"] = type_name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        output_id = d.pop("outputId", UNSET)

        name_ref = d.pop("nameRef", UNSET)

        allowed_labels_expr = d.pop("allowedLabelsExpr", UNSET)

        allowed_values_expr = d.pop("allowedValuesExpr", UNSET)

        type_name = d.pop("typeName", UNSET)

        decision_output_metadata = cls(
            output_id=output_id,
            name_ref=name_ref,
            allowed_labels_expr=allowed_labels_expr,
            allowed_values_expr=allowed_values_expr,
            type_name=type_name,
        )

        decision_output_metadata.additional_properties = d
        return decision_output_metadata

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
