from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.object_dependent import ObjectDependent


T = TypeVar("T", bound="ObjectDependentList")


@_attrs_define
class ObjectDependentList:
    """The design objects that reference a given object, as recorded in the dependency index.

    Attributes:
        object_ (str | Unset): The identifier the reading is about, echoed back in its resolved form — a UUID or a
            fully-qualified type name, whichever was asked for. Echoed so a caller walking a graph can tell which hop a
            response belongs to.
        dependents (list[ObjectDependent] | Unset): Array of objects that reference this object
        total_count (int | Unset): Total number of dependents found
    """

    object_: str | Unset = UNSET
    dependents: list[ObjectDependent] | Unset = UNSET
    total_count: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_

        dependents: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.dependents, Unset):
            dependents = []
            for dependents_item_data in self.dependents:
                dependents_item = dependents_item_data.to_dict()
                dependents.append(dependents_item)

        total_count = self.total_count

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if object_ is not UNSET:
            field_dict["object"] = object_
        if dependents is not UNSET:
            field_dict["dependents"] = dependents
        if total_count is not UNSET:
            field_dict["totalCount"] = total_count

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.object_dependent import ObjectDependent  # noqa: PLC0415

        d = dict(src_dict)
        object_ = d.pop("object", UNSET)

        _dependents = d.pop("dependents", UNSET)
        dependents: list[ObjectDependent] | Unset = UNSET
        if _dependents is not UNSET:
            dependents = []
            for dependents_item_data in _dependents:
                dependents_item = ObjectDependent.from_dict(dependents_item_data)

                dependents.append(dependents_item)

        total_count = d.pop("totalCount", UNSET)

        object_dependent_list = cls(
            object_=object_,
            dependents=dependents,
            total_count=total_count,
        )

        object_dependent_list.additional_properties = d
        return object_dependent_list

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
