from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="DataStoreEntityRequest")


@_attrs_define
class DataStoreEntityRequest:
    """An entity to map, addressed by the custom data type's qualified name.

    Attributes:
        type_reference (str): Qualified XML name of the custom data type to map, e.g.
            "{urn:com:appian:types:MyApp}OrderItem". Copy it verbatim from a custom data type list, get or create response.
            The numeric ``id`` is a per-version pointer and is not accepted here.
             Example: {urn:com:appian:types:MyApp}OrderItem.
        name (str | Unset): Entity name. Defaults to the custom data type's own name. Two entities in one store may not
            share a name, and one store may not map the same type twice.
    """

    type_reference: str
    name: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        type_reference = self.type_reference

        name = self.name

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "typeReference": type_reference,
            }
        )
        if name is not UNSET:
            field_dict["name"] = name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_reference = d.pop("typeReference")

        name = d.pop("name", UNSET)

        data_store_entity_request = cls(
            type_reference=type_reference,
            name=name,
        )

        return data_store_entity_request
