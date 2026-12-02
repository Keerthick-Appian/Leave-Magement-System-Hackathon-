from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CustomDataTypePersistenceTable")


@_attrs_define
class CustomDataTypePersistenceTable:
    """The table the type states, from ``@Table``. Absent when ``measured`` is false.

    Attributes:
        stated (bool): Whether the type carries a ``@Table`` annotation at all. When false, ``name`` and ``schema`` are
            absent rather than null — there is no reading to report.
        name (None | str | Unset): The stated table name. Present only when ``stated`` is true, and null then if the
            annotation names no table (a bare ``@Table()``).
        schema (None | str | Unset): The stated database schema. Present only when ``stated`` is true, and null then if
            the annotation names no schema — naming one is optional and the database's default applies.
    """

    stated: bool
    name: None | str | Unset = UNSET
    schema: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        stated = self.stated

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        schema: None | str | Unset
        if isinstance(self.schema, Unset):
            schema = UNSET
        else:
            schema = self.schema

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "stated": stated,
            }
        )
        if name is not UNSET:
            field_dict["name"] = name
        if schema is not UNSET:
            field_dict["schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        stated = d.pop("stated")

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_schema(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        schema = _parse_schema(d.pop("schema", UNSET))

        custom_data_type_persistence_table = cls(
            stated=stated,
            name=name,
            schema=schema,
        )

        custom_data_type_persistence_table.additional_properties = d
        return custom_data_type_persistence_table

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
