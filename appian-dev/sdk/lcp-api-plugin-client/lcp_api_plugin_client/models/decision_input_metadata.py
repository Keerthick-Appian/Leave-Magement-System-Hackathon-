from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="DecisionInputMetadata")


@_attrs_define
class DecisionInputMetadata:
    """The designer's metadata for one input of a decision.

    Where the allowed-labels and allowed-values expressions actually live. The platform's save lifts them out of the
    definition and stores them here, leaving the definition carrying the restriction without its expressions — so an
    edit to what a lookup offers has to be made in this list and not in `expression`, and a search of the definition
    text for it will find nothing.

        Attributes:
            input_id (int | Unset): The id of the input this entry describes; the pairing key. Meaningless outside its list,
                which is why the list is written whole rather than per entry. Example: 2.
            name_ref (str | Unset): The input's name, as the platform cached it. Its own javadoc says it is "only used for
                impact analysis" — so it is a copy and not the authority. `inputs` is. Example: amount.
            allowed_labels_expr (str | Unset): An expression for the labels the designer offers for this input. Example:
                {"low","high"}.
            allowed_values_expr (str | Unset): An expression for the values those labels stand for. Example: {1,1000}.
    """

    input_id: int | Unset = UNSET
    name_ref: str | Unset = UNSET
    allowed_labels_expr: str | Unset = UNSET
    allowed_values_expr: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        input_id = self.input_id

        name_ref = self.name_ref

        allowed_labels_expr = self.allowed_labels_expr

        allowed_values_expr = self.allowed_values_expr

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if input_id is not UNSET:
            field_dict["inputId"] = input_id
        if name_ref is not UNSET:
            field_dict["nameRef"] = name_ref
        if allowed_labels_expr is not UNSET:
            field_dict["allowedLabelsExpr"] = allowed_labels_expr
        if allowed_values_expr is not UNSET:
            field_dict["allowedValuesExpr"] = allowed_values_expr

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        input_id = d.pop("inputId", UNSET)

        name_ref = d.pop("nameRef", UNSET)

        allowed_labels_expr = d.pop("allowedLabelsExpr", UNSET)

        allowed_values_expr = d.pop("allowedValuesExpr", UNSET)

        decision_input_metadata = cls(
            input_id=input_id,
            name_ref=name_ref,
            allowed_labels_expr=allowed_labels_expr,
            allowed_values_expr=allowed_values_expr,
        )

        decision_input_metadata.additional_properties = d
        return decision_input_metadata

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
