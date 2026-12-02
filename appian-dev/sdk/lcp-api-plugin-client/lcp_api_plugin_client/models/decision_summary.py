from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="DecisionSummary")


@_attrs_define
class DecisionSummary:
    """Lightweight summary of a decision for list responses. Omits the expression, inputs and metadata — a decision's
    expression is its whole generated table, several kilobytes on its own. Use `GET /decisions/{uuid}` for the full
    object.

        Attributes:
            uuid (str): The decision's identifier. Example: _a-0000f020-147f-8000-9bc8-011c48011c48_20412.
            name (str): Display name. This is what `rule!` addresses. Example: routeByAmount.
            description (str | Unset): Description of the decision; empty when unset. Example: which approver tier an amount
                needs.
    """

    uuid: str
    name: str
    description: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        uuid = self.uuid

        name = self.name

        description = self.description

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "uuid": uuid,
                "name": name,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        uuid = d.pop("uuid")

        name = d.pop("name")

        description = d.pop("description", UNSET)

        decision_summary = cls(
            uuid=uuid,
            name=name,
            description=description,
        )

        decision_summary.additional_properties = d
        return decision_summary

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
