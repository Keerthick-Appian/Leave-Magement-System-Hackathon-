from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="CustomDataTypeFieldRequest")


@_attrs_define
class CustomDataTypeFieldRequest:
    """Field definition for create/update operations.

    On create, an omitted property takes its documented default. On update, an omitted property leaves the field's
    current value alone — so these properties carry no schema-level ``default``, because absence has to reach the server
    as absence rather than as a value.

    **These five properties are the whole writable surface.** A read of a field reports its full persistence mapping —
    ``columnName``, ``nullable``, ``precision``, ``scale``, ``generatedValue``, ``lob``, ``temporal`` and the raw
    ``jpaAnnotations`` — and none of them can be set here.

    They are, however, **preserved**: an update writes only the properties named below and carries every other
    annotation forward untouched, so editing a field's length does not cost it its ``@Column(name)`` or its
    ``@GeneratedValue``. To change an annotation this endpoint cannot express, edit the CDT in the Appian Designer.

    Sending one of those read-only properties is **refused with a 400 naming it**, unless the value is identical to what
    a read reported. So a field can be read, edited in one writable property and sent back whole — that is the intended
    way to make a single change — while an attempt to alter a read-only property is an error rather than a silent no-op.
    On create there is nothing to echo, so stating any of them at all is refused.

        Attributes:
            name (str): Field name (camelCase identifier).
            type_ (str): Appian type name or CDT QName.
            multiple (bool | Unset): True for a list-typed field. Defaults to false on create; on update, omit to keep the
                field's current cardinality.
            primary_key (bool | Unset): True to mark as the primary key. Defaults to false on create; on update, omit to
                keep the field's current primary-key state, or send false to drop it.
            length (int | None | Unset): Column length for Text fields (255 or 4000). Ignored for non-Text types. On update,
                omit to keep the current length, or send null to remove the limit.
    """

    name: str
    type_: str
    multiple: bool | Unset = UNSET
    primary_key: bool | Unset = UNSET
    length: int | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        type_ = self.type_

        multiple = self.multiple

        primary_key = self.primary_key

        length: int | None | Unset
        if isinstance(self.length, Unset):
            length = UNSET
        else:
            length = self.length

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
                "type": type_,
            }
        )
        if multiple is not UNSET:
            field_dict["multiple"] = multiple
        if primary_key is not UNSET:
            field_dict["primaryKey"] = primary_key
        if length is not UNSET:
            field_dict["length"] = length

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        type_ = d.pop("type")

        multiple = d.pop("multiple", UNSET)

        primary_key = d.pop("primaryKey", UNSET)

        def _parse_length(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        length = _parse_length(d.pop("length", UNSET))

        custom_data_type_field_request = cls(
            name=name,
            type_=type_,
            multiple=multiple,
            primary_key=primary_key,
            length=length,
        )

        return custom_data_type_field_request
